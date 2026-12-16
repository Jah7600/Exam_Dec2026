---
tags:
- setfit
- sentence-transformers
- text-classification
- generated_from_setfit_trainer
widget:
- text: The experimentally derived F_T matches the one derived theoretically, only
    if one assumes that the impedance of the extracellular medium is frequency-dependent,
    and varies as 1/sqrt(omega) (Warburg impedance) for frequencies between 3 and
    500 Hz.
- text: The solution is based on a reduction to Markov Decision Processes with ratio
    cost functions which do not require that the costs in the denominator are strictly
    positive.
- text: Our structure also compares favorably to mathematical structures proposed
    for connecting points in a plane e.g. nearest-neighbor graphs (Ballister et.
- text: Then the variance of the estimator of E[f(St)/Ss] is reduced using closed
    formulas, techniques based on a conditioning and a judicious choice of the number
    of simulated paths.
- text: Applications to the 3D seismic dataset over the Great South Basin in New Zealand
    demonstrate that the proposed method is capable of improving both the resolution
    and noise robustness of the first-order dip and the second-order curvature attributes,
    compared to existing methods and algorithm.
metrics:
- accuracy
pipeline_tag: text-classification
library_name: setfit
inference: true
base_model: sentence-transformers/all-MiniLM-L6-v2
---

# SetFit with sentence-transformers/all-MiniLM-L6-v2

This is a [SetFit](https://github.com/huggingface/setfit) model that can be used for Text Classification. This SetFit model uses [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) as the Sentence Transformer embedding model. A [LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html) instance is used for classification.

The model has been trained using an efficient few-shot learning technique that involves:

1. Fine-tuning a [Sentence Transformer](https://www.sbert.net) with contrastive learning.
2. Training a classification head with features from the fine-tuned Sentence Transformer.

## Model Details

### Model Description
- **Model Type:** SetFit
- **Sentence Transformer body:** [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **Classification head:** a [LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html) instance
- **Maximum Sequence Length:** 256 tokens
- **Number of Classes:** 2 classes
<!-- - **Training Dataset:** [Unknown](https://huggingface.co/datasets/unknown) -->
<!-- - **Language:** Unknown -->
<!-- - **License:** Unknown -->

### Model Sources

- **Repository:** [SetFit on GitHub](https://github.com/huggingface/setfit)
- **Paper:** [Efficient Few-Shot Learning Without Prompts](https://arxiv.org/abs/2209.11055)
- **Blogpost:** [SetFit: Efficient Few-Shot Learning Without Prompts](https://huggingface.co/blog/setfit)

### Model Labels
| Label | Examples                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|:------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0     | <ul><li>'For every input equation, the algorithm generates a finite set of substitutions.'</li><li>'Formulas and proofs are encoded as natural numbers, and functions operating on these codes are proved to be primitive recursive.'</li><li>'New vertices are introduced at midpoints of edges and the new triangles thus formed are coplanar with their parent triangles, hence the visual fidelity of the geometry is not changed.'</li></ul>                                                                                                                                                                                                                            |
| 1     | <ul><li>'The results demonstrate that an optimized tiling strategy on one GPU model is not always a good solution when execute on other GPU models, especially when some external conditions were changed.'</li><li>'We show that not all such problems are fixed-parameter tractable parameterized by MATH , by exhibiting a property defined by three forbidden patterns for which finding a MATH -point subset with the property is MATH -complete and (assuming the exponential time hypothesis) cannot be solved in time MATH .'</li><li>'However, compared to SIFT and HOG, we understand much less about the nature of the features learned by large CNNs.'</li></ul> |

## Uses

### Direct Use for Inference

First install the SetFit library:

```bash
pip install setfit
```

Then you can load this model and run inference.

```python
from setfit import SetFitModel

# Download from the 🤗 Hub
model = SetFitModel.from_pretrained("setfit_model_id")
# Run inference
preds = model("Our structure also compares favorably to mathematical structures proposed for connecting points in a plane e.g. nearest-neighbor graphs (Ballister et.")
```

<!--
### Downstream Use

*List how someone could finetune this model on their own dataset.*
-->

<!--
### Out-of-Scope Use

*List how the model may foreseeably be misused and address what users ought not to do with the model.*
-->

<!--
## Bias, Risks and Limitations

*What are the known or foreseeable issues stemming from this model? You could also flag here known failure cases or weaknesses of the model.*
-->

<!--
### Recommendations

*What are recommendations with respect to the foreseeable issues? For example, filtering explicit content.*
-->

## Training Details

### Training Set Metrics
| Training set | Min | Median | Max |
|:-------------|:----|:-------|:----|
| Word count   | 7   | 25.873 | 102 |

| Label | Training Sample Count |
|:------|:----------------------|
| 0     | 901                   |
| 1     | 99                    |

### Training Hyperparameters
- batch_size: (16, 16)
- num_epochs: (1, 16)
- max_steps: 500
- sampling_strategy: oversampling
- body_learning_rate: (2e-05, 1e-05)
- head_learning_rate: 0.01
- loss: CosineSimilarityLoss
- distance_metric: cosine_distance
- margin: 0.25
- end_to_end: False
- use_amp: False
- warmup_proportion: 0.1
- l2_weight: 0.01
- seed: 42
- eval_max_steps: -1
- load_best_model_at_end: False

### Training Results
| Epoch | Step | Training Loss | Validation Loss |
|:-----:|:----:|:-------------:|:---------------:|
| 0.002 | 1    | 0.6309        | -               |
| 0.1   | 50   | 0.3371        | -               |
| 0.2   | 100  | 0.2169        | -               |
| 0.3   | 150  | 0.1343        | -               |
| 0.4   | 200  | 0.0945        | -               |
| 0.5   | 250  | 0.0658        | -               |
| 0.6   | 300  | 0.0416        | -               |
| 0.7   | 350  | 0.0303        | -               |
| 0.8   | 400  | 0.0195        | -               |
| 0.9   | 450  | 0.0168        | -               |
| 1.0   | 500  | 0.0133        | -               |

### Framework Versions
- Python: 3.13.17
- SetFit: 1.2.0
- Sentence Transformers: 5.7.0
- Transformers: 5.24.1
- PyTorch: 2.14.1+cpu
- Datasets: 5.0.1
- Tokenizers: 0.23.3

## Citation

### BibTeX
```bibtex
@article{https://doi.org/10.48550/arxiv.2209.11055,
    doi = {10.48550/ARXIV.2209.11055},
    url = {https://arxiv.org/abs/2209.11055},
    author = {Tunstall, Lewis and Reimers, Nils and Jo, Unso Eun Seo and Bates, Luke and Korat, Daniel and Wasserblat, Moshe and Pereg, Oren},
    keywords = {Computation and Language (cs.CL), FOS: Computer and information sciences, FOS: Computer and information sciences},
    title = {Efficient Few-Shot Learning Without Prompts},
    publisher = {arXiv},
    year = {2022},
    copyright = {Creative Commons Attribution 4.0 International}
}
```

<!--
## Glossary

*Clearly define terms in order to be accessible across audiences.*
-->

<!--
## Model Card Authors

*Lists the people who create the model card, providing recognition and accountability for the detailed work that goes into its construction.*
-->

<!--
## Model Card Contact

*Provides a way for people who have updates to the Model Card, suggestions, or questions, to contact the Model Card authors.*
-->