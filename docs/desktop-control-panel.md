# Approved future direction: Native desktop control panel

## Product direction

The long-term primary interface for IPAD LLM is a native desktop application acting as the central control panel for the entire project. The goal is to operate and manage the real project directly, without depending on a browser dashboard. This direction is approved for future architectural planning; it is not implementation scope for PR #3.

The client must invoke real backend operations and display actual project state. Fake controls, simulated training and fabricated metrics are prohibited.

## Planned capabilities

### Training control
- Start, pause, resume and stop real training runs.
- Select validated training configurations, datasets and experiments.
- Monitor live progress, train/validation loss, perplexity, throughput, resource usage, logs and errors.
- Inspect run history, checkpoint state and recovery.

### Dataset management
- Browse datasets, categories, examples and processed contents.
- Import approved datasets and run validation/processing.
- Display example/token counts, provenance, licences and train/validation/held-out splits.
- Protect held-out evaluation data from accidental modification.

### Model management
- Inspect architecture, parameter counts, tokenizer configuration and vocabulary.
- Manage versions/checkpoints and load compatible artifacts.
- Compare model versions/evaluation results and export supported artifacts.

### Experiment management
- Create and inspect experiments with validated configurations.
- Compare outcomes and preserve model, tokenizer, dataset and code revisions.
- Display reproducibility information and experiment history.

### System management
- Report actual CPU, GPU, RAM, storage and engine status.
- Inspect application/training logs and manage local storage.
- Configure explicitly authorised remote storage and remote training connections.

## Intended architecture

1. **Desktop application:** user interface and project control client.
2. **Core model engine:** model, tokenizer, inference and model artifact operations.
3. **Dataset engine:** dataset import, validation, processing and storage.
4. **Training engine:** execution, monitoring, checkpointing and recovery.
5. **Application API:** secure, validated communication between client and engines.
6. **Storage layer:** local datasets, models, configurations, logs and checkpoints, plus optional authorised remote storage.

The model, dataset and training engines remain independent of the GUI. The application API is the control boundary. The desktop client calls genuine operations rather than embedding engine logic or pretending that an operation succeeded.

## Execution modes

Local laptop training and remote training are separate execution modes. The application must identify the selected target and report its real health/resources, clearly distinguishing local process status from remote job status. Remote access requires explicit authorisation and secure credential handling.

## Deferred technology decisions

The laptop operating system and specifications are not yet confirmed. Do not assume Windows, Linux or macOS; do not assume a particular CPU, GPU, RAM or storage capacity; do not select a desktop framework or impose unnecessary hardware requirements. Once the actual laptop specifications are available, research suitable desktop technologies against compatibility, performance, accessibility, packaging, maintainability and security.

## Scope boundary

PR #3 adds no GUI framework, GUI dependency, application API, engine restructuring or desktop implementation. This document preserves the approved requirement for a later, separately authorised architecture phase.
