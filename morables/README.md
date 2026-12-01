---
license: cc-by-nc-4.0
task_categories:
- text-classification
- question-answering
language:
- en
pretty_name: Moral Fables
size_categories:
- n<1K
tags:
- art
configs:
- config_name: fables_only
  data_files:
  - split: morables
    path: "Morables.json"
- config_name: mcqa
  data_files:
  - split: mcqa_not_shuffled
    path: "MCQA/MCQAMorables.json"
  - split: mcqa_shuffled
    path: "MCQA/MCQAMorables_Shuffled.json"
- config_name: binary
  data_files:
  - split: binary_not_shuffled
    path: "Binary/BinaryMorables.json"
  - split: binary_shuffled
    path: "Binary/BinaryMorables_Shuffled.json"
- config_name: extracted_info
  data_files:
  - split: contradictions
    path: "extracted_info/contradictions.json"
  - split: tautologies
    path: "extracted_info/tautologies.json"
  - split: injected_adjectives
    path: "extracted_info/injected_adjectives.json"
  - split: morals_from_adjectives
    path: "extracted_info/morals_from_adjectives.json"
  - split: partial_story_moral
    path: "extracted_info/partial_story_moral.json"
  - split: partial_story_moral_first
    path: "extracted_info/partial_story_moral_first.json"
  - split: partial_story_moral_last
    path: "extracted_info/partial_story_moral_last.json"
- config_name: supporting_info
  data_files:
  - split: characters_and_features
    path: "extracted_info/supporting/characters_and_features.json"
  - split: alternate_story_characters
    path: "extracted_info/supporting/alternate_characters_swappable.json"
  - split: generated_morals_gpt4o
    path: "extracted_info/supporting/GenMorals4o.json"
  - split: generated_morals_claude35sonnet
    path: "extracted_info/supporting/GenMoralsClaude.json"
  - split: generated_morals_llama33
    path: "extracted_info/supporting/GenMoralsLlama.json"
- config_name: adversarial
  data_files:
  - split: pre_post_inj_not_shuffled
    path: "MCQA/pre_post_inj/MCQAMorables_Modified.json"
  - split: pre_post_inj_shuffled
    path: "MCQA/pre_post_inj/MCQAMorables_Modified_Shuffled.json"
  - split: adj_inj_not_shuffled
    path: "MCQA/adj_inj/MCQAMorables_Modified.json"
  - split: adj_inj_shuffled
    path: "MCQA/adj_inj/MCQAMorables_Modified_Shuffled.json"
  - split: adj_inj_char_swap_not_shuffled
    path: "MCQA/adj_inj_char_swap/MCQAMorables_Modified.json"
  - split: adj_inj_char_swap_shuffled
    path: "MCQA/adj_inj_char_swap/MCQAMorables_Modified_Shuffled.json"
  - split: char_swap_not_shuffled
    path: "MCQA/char_swap/MCQAMorables_Modified.json"
  - split: char_swap_shuffled
    path: "MCQA/char_swap/MCQAMorables_Modified_Shuffled.json"
  - split: post_inj_not_shuffled
    path: "MCQA/post_inj/MCQAMorables_Modified.json"
  - split: post_inj_shuffled
    path: "MCQA/post_inj/MCQAMorables_Modified_Shuffled.json"
  - split: pre_inj_not_shuffled
    path: "MCQA/pre_inj/MCQAMorables_Modified.json"
  - split: pre_inj_shuffled
    path: "MCQA/pre_inj/MCQAMorables_Modified_Shuffled.json"
  - split: pre_post_adj_not_shuffled
    path: "MCQA/pre_post_adj/MCQAMorables_Modified.json"
  - split: pre_post_adj_shuffled
    path: "MCQA/pre_post_adj/MCQAMorables_Modified_Shuffled.json"
  - split: pre_post_char_not_shuffled
    path: "MCQA/pre_post_char/MCQAMorables_Modified.json"
  - split: pre_post_char_shuffled
    path: "MCQA/pre_post_char/MCQAMorables_Modified_Shuffled.json"
  - split: pre_post_char_adj_not_shuffled
    path: "MCQA/pre_post_char_adj/MCQAMorables_Modified.json"
  - split: pre_post_char_adj_shuffled
    path: "MCQA/pre_post_char_adj/MCQAMorables_Modified_Shuffled.json"


---
# Morables Dataset

## Description

This repository contains the dataset described in "<span style="font-variant: small-caps;">Morables</span> : A Benchmark for Assessing Abstract Moral Reasoning in LLMs with Fables", which is due to be presented at EMNLP 2025.
Each fable has an associated free-text moral, sourced from various websites and books (detailed in the paper). It is intended for use in NLP text understanding and moral inference tasks.

## Contents
- **File Format**: JSON (list of dicts)
- **Number of Records**: 709
- **Content of Each Entry**:
  - `alias`: (str) Unique ID of the fable
  - `title`: (str) Title of the Fable
  - `story`: (str) Content of the fable / short story
  - `moral`: (str) Moral of the story
- **List of files**:
  - `Morables.json` : story/fable/moral triples;
  - `MCQA/MCQAMorables.json/_Shuffled.json` : MCQA base benchmark (5-choices), with and without shuffled options;
  - `extracted_info/*.json`: supporting information extracted for the creation of the MCQA benchmark;
  - `MCQA/[modification_folder]/MCQAMorables.json/_Shuffled.json` : Adversarial MCQA variants, with and without shuffled options;
  - `Binary/BinaryMorables.json/_Shuffled.json` : Binary benchmark (morals vs opposites), with and without shuffled options.

## Usage
You can load the dataset using 🤗 Datasets (requires login to Hugging Face account):

```python
from datasets import load_dataset

mcqa_dataset = load_dataset("cardiffnlp/Morables", "mcqa", split="mcqa_shuffled")
```

Or you can download the source files and load them directly:

```python
import json

with open("<file_path>.json", encoding="utf-8") as file:
    data = json.load(file)
```

## Citing this dataset

If you use this dataset in your research, please cite the main reference paper:

```
@inproceedings{marcuzzo2025morables,
      title={Morables: A Benchmark for Assessing Abstract Moral Reasoning in LLMs with Fables}, 
      author={Marcuzzo, Matteo and Zangari, Alessandro and Albarelli, Andrea and Camacho-Collados, Jose and Pilehvar, Mohammad Taher},
      year={2025},
      booktitle={Proceedings of EMNLP},
      publisher={Association of Computational Linguistics},
}
```



