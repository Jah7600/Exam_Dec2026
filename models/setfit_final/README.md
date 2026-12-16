---
tags:
- setfit
- sentence-transformers
- text-classification
- generated_from_setfit_trainer
widget:
- text: Let MATHS be a collection of linear operators on MATHS .
- text: We present a Bayesian framework for estimating the parameters associated with
    different SGWB models using data from gravitational-wave detectors.
- text: In this paper we exhibit an infinite family of independent superlinear forbidden
    subsequences.
- text: We show that deformations of a surjective morphism onto a Fano manifold of
    Picard number 1 are unobstructed and rigid modulo the automorphisms of the target,
    if the variety of minimal rational tangents of the Fano manifold is non-linear
    or finite.
- text: We find the probability that two independent walkers on a given lattice rectangle
    do not meet.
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
- **Number of Classes:** 4 classes
<!-- - **Training Dataset:** [Unknown](https://huggingface.co/datasets/unknown) -->
<!-- - **Language:** Unknown -->
<!-- - **License:** Unknown -->

### Model Sources

- **Repository:** [SetFit on GitHub](https://github.com/huggingface/setfit)
- **Paper:** [Efficient Few-Shot Learning Without Prompts](https://arxiv.org/abs/2209.11055)
- **Blogpost:** [SetFit: Efficient Few-Shot Learning Without Prompts](https://huggingface.co/blog/setfit)

### Model Labels
| Label      | Examples                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|:-----------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| background | <ul><li>'Spectral risk measures are attractive risk measures as they allow the user to obtain risk measures that reflect their risk-aversion functions.'</li><li>"The quantum dynamics of fermionic or bosonic many-body systems following external excitation can be successfully studied using two-time nonequilibrium Green's functions (NEGF) or single-time reduced density matrix methods."</li><li>'Identifying the same user across multiple OSNs is an important task as this allows us to understand the usage patterns of users among different OSNs, make recommendations when a user registers for a new OSN, and various other useful applications.'</li></ul> |
| method     | <ul><li>'To address this issue, this study develops an efficient reduced basis method (RBM)-based discrete adjoint sensitivity analysis method, which on the one hand significantly improves the efficiency of sensitivity analysis and on the other hand avoids the consistency errors caused by the continuum method.'</li><li>'A power law is postulated for both site and bond percolation thresholds.'</li><li>'In this paper, we aims to state some proprieties of willingness to pay (WTP) for partial risk reduction and links with insurance within the dual theory of decision.'</li></ul>                                                                         |
| uncertain  | <ul><li>'It is shown that a strong system of vector fields on a fiber bundle in the sense of ['</li><li>"In his book with Alan Jolis, Vers un monde sans pauvret\\'e (1997)"</li><li>'between two chromosomes that carry the same genetic loci- algebraically corresponds to the action of two automorphism pairs (or two translation pairs) over two paired DNA duplexes.'</li></ul>                                                                                                                                                                                                                                                                                        |
| result     | <ul><li>'In this paper we exhibit an infinite family of independent superlinear forbidden subsequences.'</li><li>'In many instances the two elements MATHS and MATHS can be replaced by appropriate powers MATHS and MATHS of a single element MATHS respectively.'</li><li>'The major new effect encountered on orbit is the presence of "ghosts," that is, remnant detector response to particles passing through the detector before the particle that triggered the event.'</li></ul>                                                                                                                                                                                    |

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
preds = model("Let MATHS be a collection of linear operators on MATHS .")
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
| Word count   | 4   | 23.116 | 79  |

| Label      | Training Sample Count |
|:-----------|:----------------------|
| background | 186                   |
| method     | 205                   |
| result     | 101                   |
| uncertain  | 8                     |

### Training Hyperparameters
- batch_size: (16, 16)
- num_epochs: (1, 1)
- max_steps: 1000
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
| 0.001 | 1    | 0.6727        | -               |
| 0.05  | 50   | 0.3974        | -               |
| 0.1   | 100  | 0.2290        | -               |
| 0.15  | 150  | 0.1685        | -               |
| 0.2   | 200  | 0.1376        | -               |
| 0.25  | 250  | 0.1185        | -               |
| 0.3   | 300  | 0.0968        | -               |
| 0.35  | 350  | 0.0539        | -               |
| 0.4   | 400  | 0.0344        | -               |
| 0.45  | 450  | 0.0247        | -               |
| 0.5   | 500  | 0.0113        | -               |
| 0.55  | 550  | 0.0101        | -               |
| 0.6   | 600  | 0.0102        | -               |
| 0.65  | 650  | 0.0067        | -               |
| 0.7   | 700  | 0.0066        | -               |
| 0.75  | 750  | 0.0058        | -               |
| 0.8   | 800  | 0.0031        | -               |
| 0.85  | 850  | 0.0045        | -               |
| 0.9   | 900  | 0.0030        | -               |
| 0.95  | 950  | 0.0042        | -               |
| 1.0   | 1000 | 0.0042        | -               |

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