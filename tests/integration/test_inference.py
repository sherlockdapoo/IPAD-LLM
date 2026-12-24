import tempfile
import unittest

from ipad_llm.config import ModelConfig
from ipad_llm.inference import generate_text, load_model, save_model
from ipad_llm.model import IPADLanguageModel
from ipad_llm.tokenizer import ByteBPETokenizer


class InferenceIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        alphabet = "".join(chr(value) for value in range(32, 127))
        corpus = [
            f"{left}{right} {right}{left} {left}{right}" for left in alphabet for right in alphabet
        ]
        corpus.extend(
            f"{alphabet[index:]} {alphabet[:index]} {alphabet[index:]}"
            for index in range(len(alphabet))
        )
        cls.tokenizer = ByteBPETokenizer.train_from_iterator(corpus)

    def test_saved_model_loads_and_generates_on_cpu(self) -> None:
        config = ModelConfig(
            vocab_size=8192,
            tokenizer_revision=self.tokenizer.revision,
        )
        model = IPADLanguageModel(config)
        with tempfile.TemporaryDirectory() as directory:
            save_model(model, self.tokenizer, directory)
            loaded_model, loaded_tokenizer = load_model(directory, device="cpu")
            generated = loaded_model.generate(
                loaded_tokenizer.encode("hello"),
                max_new_tokens=3,
                eos_token_id=loaded_tokenizer.token_id("[EOS]"),
            )
            self.assertLessEqual(len(generated), 8)
            self.assertEqual(loaded_model.device.type, "cpu")
            self.assertIs(
                loaded_model.token_embedding.weight,
                loaded_model.output_projection.weight,
            )
            generated_text = generate_text(
                loaded_model,
                loaded_tokenizer,
                "hello",
                max_new_tokens=2,
            )
            self.assertIsInstance(generated_text, str)

    def test_generation_rejects_prompt_longer_than_context(self) -> None:
        config = ModelConfig(
            vocab_size=8192,
            max_context_length=4,
            tokenizer_revision=self.tokenizer.revision,
        )
        model = IPADLanguageModel(config)
        with self.assertRaises(ValueError):
            model.generate([1, 2, 3, 4, 5], max_new_tokens=1)

    def test_model_and_tokenizer_vocabulary_mismatch_fails(self) -> None:
        config = ModelConfig(vocab_size=8191, tokenizer_revision=self.tokenizer.revision)
        model = IPADLanguageModel(config)
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                save_model(model, self.tokenizer, directory)

    def test_model_and_tokenizer_pad_id_mismatch_fails(self) -> None:
        config = ModelConfig(
            vocab_size=8192,
            pad_token_id=2,
            tokenizer_revision=self.tokenizer.revision,
        )
        model = IPADLanguageModel(config)
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                save_model(model, self.tokenizer, directory)


if __name__ == "__main__":
    unittest.main()
