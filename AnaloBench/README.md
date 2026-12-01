---
license: apache-2.0
task_categories:
- text-classification
language:
- en
size_categories:
- 10K<n<100K
configs:
- config_name: T1S1-Full
  data_files: "AnaloBench-T1-Full-S1.csv"
- config_name: T1S10-Full
  data_files: "AnaloBench-T1-Full-S10.csv"
- config_name: T1S30-Full
  data_files: "AnaloBench-T1-Full-S30.csv"
- config_name: T1S1-Subset
  data_files: "AnaloBench-T1-Subset-S1.csv"
- config_name: T1S10-Subset
  data_files: "AnaloBench-T1-Subset-S10.csv"
- config_name: T1S30-Subset
  data_files: "AnaloBench-T1-Subset-S30.csv"
- config_name: T2S1
  data_files: "AnaloBench-T2-S1.csv"
- config_name: T2S10
  data_files: "AnaloBench-T2-S10.csv"
- config_name: T2S30
  data_files: "AnaloBench-T2-S30.csv"
---

# Dataset Card for Dataset Name

<!-- Provide a quick summary of the dataset. -->


How should we understand each split name? Here is your guide:  

This dataset includes two Analogy Tasks: 
 - **`T1`: Classification task:** Task 1 is a smaller task that requires models to select the story most analogous from *four* options.
 - **`T2`: Retrieval task** Task 2 is a larger task where models are tasked with choosing the most analogous story out of aboout 200 candidate stories.

Each task comes in with different lenghts:  
 - **`S1`:**: each story is 1-sentence long. 
 - **`S10`:**: each story is ~10-sentence long.
 - **`S50`:**: each story is ~50-sentence long.

### Definition of the fields for T1:
Here are the definition of the fields: 
 - `Sentence`: is a single story gist of `Story`. Unless it's the 1-sentence scenario, this is **not** meant to be used.  
 - `Story`: is the input story. Depending on the category name, this may be 1-sentence, 10-sentences or 50-sentences. 
 - `Options`: are 4 candidate stories. Only one of them is analogous to `Story`.
 - `label`: is the index of the analogous story in `Options`. 


### Definition of the fields for T2:
Here are the definition of the fields: 
 - `Sentence`: is a single story gist of `Story`. Unless it's the 1-sentence scenario, this is **not** meant to be used.  
 - `Story`: is the input story. Depending on the category name, this may be 1-sentence, 10-sentences or 50-sentences. 
 - `Options`: are many candidate stories. The goal is to identify the indices of the stories that are analogous to the input `Story`.
 - `Indices`: is the list of indeces of the stories from `Options` that are analogous to `Story`. 
 

## Dataset Details


### Dataset Sources

<!-- Provide the basic links for the dataset. -->

- **Repository:** [AnaloBench](https://github.com/JHU-CLSP/AnaloBench/tree/main)
- **Paper:** [AnaloBench: Benchmarking the Identification of Abstract and Long-context Analogies](https://arxiv.org/abs/2402.12370)


### Direct Use

<!-- This section describes suitable use cases for the dataset. -->

This dataset has been designed to enhance the analogy abilities of language models. It aims to provide a robust foundation for language models to excel in analogical reasoning.


## Dataset Structure

<!-- This section provides a description of the dataset fields, and additional information about the dataset structure such as criteria used to create the splits, relationships between data points, etc. -->

### Curation Rationale

<!-- Motivation for the creation of this dataset. -->

For additional information, please consult the paper.

### Source Data

<!-- This section describes the source data (e.g. news text and headlines, social media posts, translated sentences, ...). -->
For additional information, please consult the paper.

#### Data Collection and Processing

<!-- This section describes the data collection and processing process such as data selection criteria, filtering and normalization methods, tools and libraries used, etc. -->

For additional information, please consult the paper.


### Annotations

<!-- If the dataset contains annotations which are not part of the initial data collection, use this section to describe them. -->

#### Annotation process

<!-- This section describes the annotation process such as annotation tools used in the process, the amount of data annotated, annotation guidelines provided to the annotators, interannotator statistics, annotation validation, etc. -->

For additional information, please consult the paper.

### Recommendations

<!-- This section is meant to convey recommendations with respect to the bias, risk, and technical limitations. -->

Users should be made aware of the risks, biases and limitations of the dataset. More information needed for further recommendations.

## Citation

<!-- If there is a paper or blog post introducing the dataset, the APA and Bibtex information for that should go in this section. -->

**BibTeX:**
```
@misc{ye2024analobench,
      title={AnaloBench: Benchmarking the Identification of Abstract and Long-context Analogies}, 
      author={Xiao Ye and Andrew Wang and Jacob Choi and Yining Lu and Shreya Sharma and Lingfeng Shen and Vijay Tiyyala and Nicholas Andrews and Daniel Khashabi},
      year={2024},
      eprint={2402.12370},
      archivePrefix={arXiv},
      primaryClass={cs.CL}
}
```

## Dataset Card Contact

[Xiao Ye](mailto:xiaoye723000@gmail.com)