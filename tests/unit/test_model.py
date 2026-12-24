import unittest

import torch

from ipad_llm.model import (
    DEFAULT_CONFIG,
    IPADLanguageModel,
    RotaryEmbedding,
    count_parameters,
)


class ModelArchitectureTests(unittest.TestCase):
    def setUp(self) -> None:
        self.model = IPADLanguageModel(DEFAULT_CONFIG)
        self.model.eval()

    def test_default_parameter_count_matches_architecture(self) -> None:
        self.assertEqual(count_parameters(self.model), 5_310_720)
        self.assertEqual(count_parameters(self.model), DEFAULT_CONFIG.expected_parameters)

    def test_input_and_output_embeddings_are_tied(self) -> None:
        self.assertIs(
            self.model.token_embedding.weight,
            self.model.output_projection.weight,
        )

    def test_approved_default_architecture_and_bias_free_projections(self) -> None:
        self.assertEqual(DEFAULT_CONFIG.vocab_size, 8192)
        self.assertEqual(DEFAULT_CONFIG.num_layers, 4)
        self.assertEqual(DEFAULT_CONFIG.hidden_size, 256)
        self.assertEqual(DEFAULT_CONFIG.num_attention_heads, 4)
        self.assertEqual(DEFAULT_CONFIG.head_dimension, 64)
        self.assertEqual(DEFAULT_CONFIG.intermediate_size, 704)
        self.assertEqual(DEFAULT_CONFIG.max_context_length, 512)
        self.assertEqual(DEFAULT_CONFIG.dropout, 0.0)
        for module in self.model.modules():
            if isinstance(module, torch.nn.Linear):
                self.assertIsNone(module.bias)

    def test_logits_have_expected_shape(self) -> None:
        token_ids = torch.randint(0, DEFAULT_CONFIG.vocab_size, (2, 17))
        logits = self.model(token_ids)
        self.assertEqual(tuple(logits.shape), (2, 17, DEFAULT_CONFIG.vocab_size))
        self.assertEqual(logits.dtype, torch.float32)

    def test_future_tokens_do_not_change_earlier_logits(self) -> None:
        first = torch.tensor([[10, 11, 12, 13]])
        changed_future = torch.tensor([[10, 11, 90, 91]])
        with torch.no_grad():
            logits_a = self.model(first)
            logits_b = self.model(changed_future)
        torch.testing.assert_close(logits_a[:, :2], logits_b[:, :2], rtol=0, atol=0)

    def test_padding_tokens_do_not_change_valid_prefix_logits(self) -> None:
        first = torch.tensor([[10, 11, 12, 0, 0]])
        second = torch.tensor([[10, 11, 12, 88, 99]])
        mask = torch.tensor([[1, 1, 1, 0, 0]], dtype=torch.bool)
        with torch.no_grad():
            logits_a = self.model(first, attention_mask=mask)
            logits_b = self.model(second, attention_mask=mask)
        torch.testing.assert_close(logits_a[:, :3], logits_b[:, :3], rtol=0, atol=0)

    def test_left_padding_does_not_change_valid_token_logits(self) -> None:
        unpadded = torch.tensor([[10, 11, 12]])
        left_padded = torch.tensor([[1, 1, 10, 11, 12]])
        mask = torch.tensor([[0, 0, 1, 1, 1]], dtype=torch.bool)
        with torch.no_grad():
            logits_a = self.model(unpadded)
            logits_b = self.model(left_padded, attention_mask=mask)
        torch.testing.assert_close(logits_a, logits_b[:, 2:], rtol=1e-5, atol=1e-6)

    def test_all_padding_loss_is_finite_zero(self) -> None:
        token_ids = torch.full((2, 8), DEFAULT_CONFIG.pad_token_id, dtype=torch.long)
        logits = self.model(token_ids, attention_mask=torch.zeros_like(token_ids, dtype=torch.bool))
        loss = self.model.compute_loss(logits, token_ids)
        self.assertTrue(torch.isfinite(loss))
        self.assertEqual(loss.item(), 0.0)

    def test_padding_targets_are_excluded_from_loss(self) -> None:
        logits = torch.randn(1, 5, DEFAULT_CONFIG.vocab_size)
        targets_a = torch.tensor([[1, 2, 3, 0, 0]])
        targets_b = torch.tensor([[1, 2, 3, 44, 55]])
        valid = torch.tensor([[1, 1, 1, 0, 0]], dtype=torch.bool)
        loss_a = self.model.compute_loss(logits, targets_a, attention_mask=valid)
        loss_b = self.model.compute_loss(logits, targets_b, attention_mask=valid)
        torch.testing.assert_close(loss_a, loss_b)

    def test_gradient_propagates(self) -> None:
        token_ids = torch.randint(1, DEFAULT_CONFIG.vocab_size, (2, 12))
        loss = self.model.compute_loss(self.model(token_ids), token_ids)
        loss.backward()
        self.assertIsNotNone(self.model.token_embedding.weight.grad)
        self.assertTrue(torch.isfinite(self.model.token_embedding.weight.grad).all())

    def test_unknown_architecture_version_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            type(DEFAULT_CONFIG)(architecture_version="unknown-v99")

    def test_context_limit_is_enforced(self) -> None:
        token_ids = torch.ones((1, DEFAULT_CONFIG.max_context_length + 1), dtype=torch.long)
        with self.assertRaises(ValueError):
            self.model(token_ids)

    def test_initialisation_is_reproducible(self) -> None:
        first = IPADLanguageModel(DEFAULT_CONFIG)
        second = IPADLanguageModel(DEFAULT_CONFIG)
        for left, right in zip(first.parameters(), second.parameters(), strict=True):
            torch.testing.assert_close(left, right, rtol=0, atol=0)

    def test_rope_uses_supplied_position_ids(self) -> None:
        rope = RotaryEmbedding(head_dimension=64)
        values = torch.randn(1, 1, 3, 64)
        positions_a = torch.tensor([[0, 1, 2]])
        positions_b = torch.tensor([[4, 5, 6]])
        rotated_a = rope.apply_rope(values, positions_a)
        rotated_b = rope.apply_rope(values, positions_b)
        self.assertEqual(rotated_a.shape, values.shape)
        self.assertFalse(torch.equal(rotated_a, rotated_b))


if __name__ == "__main__":
    unittest.main()
