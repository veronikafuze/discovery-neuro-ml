# Generated cross-disciplinary hypotheses

Generated: 2026-11-30 19:18

## Hypothesis 1 (quality=4.55, similarity=0.4449)

**Paper A:** [Bearing, heading and the perceptual geometry of collective motion](http://arxiv.org/abs/2611.07214v1)

**Paper B:** [SpatialToM: Modeling Multi-Agent Theory of Mind for Embodied Spatial Intelligence](http://arxiv.org/abs/2611.36849v1)

HYPOTHESIS: What if we apply the harmonic theory's projection geometry from Paper A to improve the perception and reasoning about perspective in Paper B's SpatialToM benchmark?

RATIONALE: Both papers deal with understanding and modeling the spatial relationships and interactions between agents. The harmonic theory's use of bearing and projection geometry in Paper A provides a robust method for understanding the spatial orientation of neighbors, which could be directly applied to enhance the perception and reasoning about perspective in Paper B's SpatialToM framework. This shared geometric principle could enable more accurate reconstruction of others' mental states and actions in an intersubjective spatial intelligence setting.

HOW TO TEST: Implement the harmonic theory's projection geometry in the Perception (L0) tier of the SpatialToM benchmark. Evaluate the improvement in agents' performance in tasks that require understanding others' perspectives and spatial orientations, such as predicting an agent's next action based on its observed behavior and spatial configuration.

NOVELTY: The harmonic theory's use of projection geometry to determine coupling coefficients based on bearing is a specific method that is not directly applied to the task of modeling theory of mind in Paper B, which focuses on reasoning about others' mental states and actions from spatial and temporal data.

---

## Hypothesis 2 (quality=4.23, similarity=0.5716)

**Paper A:** [Multimodal Scaling Laws for Task & Data-Optimized Models of Visual Cortex](http://arxiv.org/abs/2611.36740v1)

**Paper B:** [Benchmarking EEG Foundation Models for Decoding Alzheimer's Disease-Relevant Neural Dynamics](http://arxiv.org/abs/2611.36759v1)

HYPOTHESIS: What if we apply task-optimized neural network architectures from Paper A to improve the alignment of EEG-FMs with Alzheimer's disease-relevant neural dynamics in Paper B?

RATIONALE: Both papers deal with the alignment of neural network models with neural data, albeit in different contexts. Paper A provides a systematic approach to optimizing neural network architectures for better alignment with various neural datasets, which could be directly applied to the specific task of decoding Alzheimer's disease-relevant neural dynamics in EEG data, as described in Paper B. This shared principle of model optimization for better alignment with neural data could enhance the performance of EEG-FMs in accurately detecting and monitoring Alzheimer's disease.

HOW TO TEST: Evaluate the performance of EEG-FMs pre-trained with task-optimized architectures from Paper A on a benchmark dataset of EEG recordings from individuals with and without Alzheimer's disease. Compare the results to those obtained using standard pre-trained EEG-FMs from Paper B to measure the improvement in sensitivity, specificity, and overall accuracy in detecting Alzheimer's disease-related neural dynamics.

NOVELTY: The specific capability of task-optimized neural network architectures, as explored in Paper A, has not been applied to EEG-FMs for decoding Alzheimer's disease-relevant neural dynamics, as detailed in Paper B, which primarily focuses on benchmarking and optimizing EEG-FMs for this task.

---

## Hypothesis 3 (quality=4.2, similarity=0.4573)

**Paper A:** [Mind-wandering preserves word-level coupling while disrupting comprehension](http://arxiv.org/abs/2611.14814v1)

**Paper B:** [Shared KV Heads, Sliding Windows, and Vocabulary Size: Measured Memory and Retrieval Trade-offs in LLaMA 7B, Mistral 7B, and Qwen2.5-7B](http://arxiv.org/abs/2611.37273v1)

HYPOTHESIS: What if we apply the eye-tracking analysis of word-level coupling during mind-wandering from Paper A to evaluate the memory and retrieval trade-offs in language models from Paper B?

RATIONALE: Both papers explore the underlying mechanisms that guide human and machine processing of language. In Paper A, the analysis of eye-tracking data reveals how certain word properties (frequency, length, and surprisal) influence eye movements during mind-wandering. Similarly, in Paper B, the memory and retrieval trade-offs in language models are influenced by the design choices regarding key-value heads and sliding windows. By applying the word-level coupling analysis from Paper A, we can gain insights into how these design choices affect the model's ability to efficiently retrieve and process information.

HOW TO TEST: Conduct a study where participants are asked to read text passages while a language model (e.g., Qwen2.5-7B) processes the same text. Use eye-tracking to measure where participants look and correlate this with the model's memory and retrieval patterns. Analyze whether the model's sliding window size and key-value head count influence the word-level coupling observed in the eye-tracking data.

NOVELTY: The specific capability of analyzing word-level coupling during mind-wandering from Paper A has not been applied to evaluate the memory and retrieval trade-offs in language models from Paper B, providing a novel perspective on understanding the cognitive and computational processes involved in language comprehension.

---

## Hypothesis 4 (quality=4.05, similarity=0.4771)

**Paper A:** [Does the Workspace Do the Work? A Causal Protocol for Verifying Global-Workspace Computation in a Language Model](http://arxiv.org/abs/2611.26018v1)

**Paper B:** [Object-Flow Machine Learning: Operation-Level Surrogate Modeling for Self-Driving Laboratories](http://arxiv.org/abs/2611.36987v1)

HYPOTHESIS: What if we apply the causal protocol from Paper A to assess the knowledge reuse in surrogate models from Paper B?

RATIONALE: Both papers address the challenge of understanding how information is processed and utilized in complex systems. Paper A introduces a causal protocol to discern the true computation performed by a global workspace, while Paper B seeks to improve surrogate models by reusing knowledge at the operation level. By applying the causal protocol from Paper A to analyze the operation-level knowledge reuse in surrogate models, we can gain deeper insights into how information is actually processed and combined in these models.

HOW TO TEST: Develop a surrogate model for a self-driving laboratory protocol using operation-level data and apply the causal protocol from Paper A to determine if and how knowledge is being reused across different protocols. Metrics such as the degree of information broadcast and the accuracy of predictions can be used to validate the hypothesis.

NOVELTY: The causal protocol from Paper A provides a method to disentangle the true computation from the influence of external knowledge, which is a capability missing in the context of operation-level surrogate modeling in Paper B.

---

## Hypothesis 5 (quality=4.03, similarity=0.4707)

**Paper A:** [Mean-field theory of neural networks: from spikes to firing rates](http://arxiv.org/abs/2611.17512v1)

**Paper B:** [What Can a Time Series of Loss, Weight Norm, or Neuron Activation Reveal About a Neural Network?](http://arxiv.org/abs/2611.37938v1)

HYPOTHESIS: What if we apply mean-field theory from Paper A to analyze the local intrinsic dimension of delay vectors from Paper B?

RATIONALE: Both papers deal with the macroscopic analysis of neural systems. Mean-field theory in Paper A provides a framework for understanding neural activity at a population level, which can be analogous to analyzing the collective behavior of neurons in Paper B. By applying mean-field theory, we can infer the underlying dynamics and structure of neural networks from the time series of loss or neuron activation, providing a bridge between microscopic and macroscopic observations.

HOW TO TEST: We can test this hypothesis by applying mean-field theory to compute the local intrinsic dimension of delay vectors for neural network training data. Specifically, we can estimate the local intrinsic dimension using the MacKay-Ghahramani estimator and compare it with the results obtained directly from the training loss or neuron activation data. We expect that the mean-field theory will reveal underlying patterns and dimensions that are consistent with the network's learning dynamics.

NOVELTY: The MacKay-Ghahramani estimator in Paper B relies on local nearest-neighbor distances to estimate the intrinsic dimension, which does not inherently consider the macroscopic population dynamics described by mean-field theory in Paper A. Integrating mean-field theory can provide a deeper understanding of the network's collective behavior during training, which is currently missing in the context of the local intrinsic dimension analysis.

---

## Hypothesis 6 (quality=4.0, similarity=0.4427)

**Paper A:** [The shape of individual differences in judgment: shared axes, personal weights, and when their spread crosses the consensus](http://arxiv.org/abs/2611.22440v1)

**Paper B:** [A Boltzmann Kernel for Discrete Diffusion: How Locality and Equivariance Explain Creativity](http://arxiv.org/abs/2611.37573v1)

HYPOTHESIS: What if we apply the shared axes framework from Paper A to optimize the denoiser of the discrete diffusion model in Paper B?

RATIONALE: Both papers deal with understanding and modeling complex, high-dimensional spaces. Paper A identifies a shared axes framework that can explain individual differences in judgments, while Paper B focuses on the optimal denoiser for discrete diffusion models. The shared axes framework could provide a structured way to understand and optimize the denoiser, leveraging the underlying shared dimensions that Paper A has identified.

HOW TO TEST: We can apply the shared axes framework to the discrete diffusion model by reweighting the shared dimensions to match the individual judgment spaces derived from Paper A. Then, we can evaluate the model's performance on a test set, measuring improvements in denoising accuracy and generalization to unseen data.

NOVELTY: The shared axes framework, which has been used to explain individual differences in judgments, is not directly applied to optimizing denoisers in discrete diffusion models, highlighting a potential new approach to enhancing model generalization.

---

## Hypothesis 7 (quality=3.88, similarity=0.6001)

**Paper A:** [Accuracy of Noise Ceiling Estimators for Brain Scores](http://arxiv.org/abs/2611.32792v1)

**Paper B:** [Benchmarking EEG Foundation Models for Decoding Alzheimer's Disease-Relevant Neural Dynamics](http://arxiv.org/abs/2611.36759v1)

HYPOTHESIS: What if we apply noise ceiling estimators from Paper A to improve the robustness and generalizability of EEG foundation models for decoding Alzheimer's disease (AD) neural dynamics in Paper B?

RATIONALE: Both papers deal with noisy signals and the limitations imposed by these noise levels. Paper A provides methods to estimate the noise ceiling, which can help understand the maximum achievable performance of brain score models. By applying these noise ceiling estimators to EEG-FMs in Paper B, we can better understand the limits of the models and potentially improve their performance and reliability in detecting AD neural dynamics.

HOW TO TEST: We can first apply the noise ceiling estimators from Paper A to the EEG-FMs used in Paper B to determine the theoretical upper bound of performance for decoding AD-related neural dynamics. Then, we can compare the actual performance of the EEG-FMs against this theoretical ceiling and evaluate whether the models can achieve near-optimality. Additionally, we can conduct cross-validation experiments to assess the robustness and generalizability of the EEG-FMs under different noise conditions.

NOVELTY: The noise ceiling estimators from Paper A offer a method to precisely quantify the limits of model performance in the presence of noise, which is a specific capability not directly addressed in the context of developing EEG-FMs for AD diagnosis in Paper B.

---

## Hypothesis 8 (quality=3.88, similarity=0.4626)

**Paper A:** [Connectivity from activity in spiking neural networks](http://arxiv.org/abs/2611.21592v1)

**Paper B:** [Gauge Fields in Neural Network Field Theory](http://arxiv.org/abs/2611.36751v1)

HYPOTHESIS: What if we apply the decomposition of connectivity into monosynaptic, disynaptic, and higher order paths from Paper A to engineer Abelian gauge fields in neural network field theory as described in Paper B?

RATIONALE: Both papers utilize mathematical decompositions to understand neural network behavior. Paper A decomposes synaptic connectivity into distinct pathways, while Paper B decomposes gauge fields into a vector of single-layer networks. The shared principle of decomposing complex systems into simpler components could be leveraged to engineer Abelian gauge fields in a more structured manner.

HOW TO TEST: Develop a neural network model that incorporates the decomposition of connectivity as described in Paper A, and use it to engineer Abelian gauge fields. Compare the resulting correlation functions and gauge invariance properties with those obtained from the method described in Paper B. If the decomposed connectivity leads to identical or similar correlation functions and gauge invariance, it will validate the hypothesis.

NOVELTY: The method for decomposing connectivity into distinct pathways in neural networks, as described in Paper A, is not explicitly utilized to engineer gauge fields in neural network field theory, which is the core of Paper B.

---

## Hypothesis 9 (quality=3.83, similarity=0.4455)

**Paper A:** [Memory flows: geometry and dynamics of sequential retrieval in input-driven Hopfield networks](http://arxiv.org/abs/2611.09995v1)

**Paper B:** [Generating Graphs for a Reason: Explanation-Conditioned Adapters for Discrete Flow Matching](http://arxiv.org/abs/2611.37801v1)

HYPOTHESIS: What if we apply the memory transition graph from Paper A to condition the discrete flow matching in Paper B?

RATIONALE: Both papers deal with the controlled evolution of states or graphs. In Paper A, the memory transition graph guides the sequential retrieval process, while in Paper B, the generation of molecular graphs is conditioned on specific properties. By applying the memory transition graph from Paper A to the discrete flow matching process in Paper B, we can guide the generation of molecular graphs to prefer certain structural motifs, thereby achieving more precise and controllable graph generation.

HOW TO TEST: Implement a discrete flow matching model for molecular graph generation, where the graph generation process is constrained by a predefined memory transition graph derived from known chemical properties. Evaluate the generated graphs for specific property targets, comparing the distribution of structural motifs in the generated graphs with those in the training dataset. If the generated graphs show a higher prevalence of desired motifs, the hypothesis is supported.

NOVELTY: The use of a memory transition graph for guiding graph generation, as described in Paper A, is a novel approach in the context of discrete flow matching for molecular graph generation, which typically conditions on property values without explicit control over the structural motifs.

---

## Hypothesis 10 (quality=3.8, similarity=0.5154)

**Paper A:** [Beyond Hierarchical Alignment: Distilling Teacher Diversity for Brain Visual Decoding](http://arxiv.org/abs/2611.36444v1)

**Paper B:** [Promises & Perils of EEG Foundation Models: On the Role of Pretraining](http://arxiv.org/abs/2611.37346v1)

HYPOTHESIS: What if we apply BHA's method of learning shared brain-visual alignment to improve the generalizability of EEG foundation models?

RATIONALE: Both papers deal with the alignment of neural signals with pre-trained models. Paper A's BHA method learns shared alignment across multiple layers of a model, which could enrich the feature space for EEG foundation models by capturing complementary structures. This shared alignment could help EEG models better generalize across tasks and EEG recordings.

HOW TO TEST: Conduct experiments where BHA is applied to pre-trained EEG models, evaluating the improvement in task performance across various EEG datasets and tasks compared to baseline models that do not use BHA. Specifically, measure the transfer learning performance of EEG models on unseen data from different tasks and subjects.

NOVELTY: Paper A introduces BHA's method of learning shared alignment across multiple layers, which is not a common practice in EEG foundation models, where pretraining typically focuses on masked prediction without considering the complementary structure captured by different layers.

---

## Hypothesis 11 (quality=3.77, similarity=0.4963)

**Paper A:** [From local competition to bump attractors:how excitation width sets capacity, interference and updating in recurrent models of visual working memory](http://arxiv.org/abs/2611.28601v1)

**Paper B:** [Shared KV Heads, Sliding Windows, and Vocabulary Size: Measured Memory and Retrieval Trade-offs in LLaMA 7B, Mistral 7B, and Qwen2.5-7B](http://arxiv.org/abs/2611.37273v1)

HYPOTHESIS: What if we apply the concept of bump attractors and their parameterized excitation width from Paper A to improve the stability and capacity of the key-value (KV) retrieval in Paper B?

RATIONALE: Both papers deal with the stability and capacity of information storage. In Paper A, the authors parameterize excitation width to optimize the stability and capacity of stored items in a bump attractor network. Similarly, in Paper B, the key-value retrieval in language models is affected by the size of the sliding window and the number of KV heads, which can limit the stability and capacity of information retrieval. By applying the bump attractor mechanism to Paper B, one can potentially enhance the stability and capacity of KV retrieval in language models.

HOW TO TEST: Implement a bump attractor mechanism in the KV retrieval process of a language model with a sliding window. Evaluate the model's performance on tasks that require long-term memory and stability, such as story continuation or coherence in long sequences. Compare the results with a baseline model that does not use the bump attractor mechanism.

NOVELTY: The bump attractor mechanism from Paper A, which is not a typical approach in the design of KV retrieval in language models as described in Paper B, provides a unique way to enhance the stability and capacity of information storage and retrieval in language models.

---

## Hypothesis 12 (quality=3.75, similarity=0.5252)

**Paper A:** [Neural strategy of cognitive map representation informs position encoding in visual transformer](http://arxiv.org/abs/2611.35686v1)

**Paper B:** [On the Dissociation of Order and Identity in Number Manifold Representations](http://arxiv.org/abs/2611.36889v1)

HYPOTHESIS: What if we apply the spatial metric derived from band cells and grid cells in the cognitive map (from Paper A) to the geometric transformations and manifold steering techniques used in representing ordered concepts (from Paper B)?

RATIONALE: Both papers deal with the representation of ordered and spatial concepts, albeit in different contexts. The cognitive map in Paper A uses spatial metrics like those from band cells and grid cells, which could be leveraged to enhance the geometric transformations and manifold steering techniques in Paper B. This connection has not been made before because the specific spatial metric from biological navigation circuits has not been applied to the computational geometry of ordered concepts in neural networks.

HOW TO TEST: Conduct experiments where the spatial metric from the cognitive map is integrated into the number manifold representations used in Paper B. Measure improvements in the effectiveness of geometric transformations and manifold steering techniques by evaluating metrics such as computational efficiency, accuracy, and the ability to respect the geometry of the number manifold.

NOVELTY: The specific spatial metric derived from band cells and grid cells in biological cognitive maps is a novel application to the geometric transformations and manifold steering techniques used in representing ordered concepts in neural networks.

---

## Hypothesis 13 (quality=3.55, similarity=0.5966)

**Paper A:** [Learning from Natural Images Untangles Number Sense](http://arxiv.org/abs/2611.33615v1)

**Paper B:** [On the Dissociation of Order and Identity in Number Manifold Representations](http://arxiv.org/abs/2611.36889v1)

HYPOTHESIS: What if we apply the numerosity-selective units learned from natural images in Paper A to the geometric transformations of number manifolds in Paper B?

RATIONALE: Both papers explore fundamental principles of learning in neural networks, with Paper A highlighting how numerosity-selective units can emerge through visual learning without explicit numerical training, and Paper B emphasizing the importance of geometric transformations in understanding number representations. The connection lies in the potential for these numerosity-selective units to respect and leverage the geometric structure of number manifolds, which could provide a novel approach to understanding and manipulating ordered concepts like numbers.

HOW TO TEST: Conduct experiments where numerosity-selective units from natural image training are transferred to a model for representing number manifolds. Measure the model's performance on tasks involving geometric transformations of numbers, such as comparing their ability to preserve order and identity during these transformations, and compare it with models that do not incorporate these selective units.

NOVELTY: The novelty lies in applying the visual learning capability from natural images (Paper A) to the geometric transformations of number manifolds (Paper B), which has not been directly addressed before.

---

## Hypothesis 14 (quality=3.5, similarity=0.4663)

**Paper A:** [An axiomatic theory of spatial and spatio-temporal receptive fields with associated predicted variabilities under geometric image transformations](http://arxiv.org/abs/2611.37089v1)

**Paper B:** [Believing Is Seeing: How Vision-Language Models Decide to Believe an Image](http://arxiv.org/abs/2611.36891v1)

HYPOTHESIS: What if we apply the principles of geometric image transformations and associated predicted variabilities from Paper A to improve the decision-making process in vision-language models as described in Paper B?

RATIONALE: Both papers explore the influence of transformations on visual perception. Paper A provides a theoretical framework for understanding how spatial and spatio-temporal receptive fields vary under geometric transformations, which is a key factor in visual perception. Paper B discusses how vision-language models integrate visual and textual information, often relying on priors when images contradict expectations. By applying the principles from Paper A, we can better model how visual transformations affect the decision-making process of these models, leading to more accurate and consistent responses.

HOW TO TEST: Introduce geometric transformations to the input images in vision-language models and measure how these transformations influence the model's preference for image-based answers over prior-based answers. Compare the results with and without transformations to assess the impact of these principles on the model's decision-making process.

NOVELTY: The specific capability from Paper A (the normative theory for visual receptive fields and their variabilities under geometric transformations) is missing in the context of improving decision-making in vision-language models as described in Paper B.

---

## Hypothesis 15 (quality=3.25, similarity=0.5129)

**Paper A:** [Family-Constrained Metamers Reveal Symmetric and Antisymmetric Organization of Visual Encoding Models](http://arxiv.org/abs/2611.35531v1)

**Paper B:** [Promises & Perils of EEG Foundation Models: On the Role of Pretraining](http://arxiv.org/abs/2611.37346v1)

HYPOTHESIS: What if we apply family-constrained metamers from visual encoding models (Paper A) to isolate the contributions of pretraining in EEG foundation models (Paper B)?

RATIONALE: Both papers deal with the challenge of understanding model representations through controlled manipulations of input data. Paper A uses family-constrained metamers to reveal the symmetric and antisymmetric organization of visual encoding models, while Paper B questions the role of pretraining in EEG foundation models. By applying the method from Paper A, we can create input patterns that preserve the pretraining-induced representations in EEG models, allowing us to isolate their contributions more precisely.

HOW TO TEST: We can design a series of input patterns using the family-constrained metamers method from Paper A, which preserve the predicted responses of pretraining in EEG models. We then evaluate how these patterns affect the performance of EEG foundation models on various tasks, comparing the results to those obtained using random or task-specific inputs. This will help us determine whether the pretraining-induced representations are indeed contributing to the model's performance.

NOVELTY: The application of family-constrained metamers from visual encoding models to the context of EEG foundation models is novel because it provides a method to isolate and validate the contributions of pretraining, which has not been done before in the EEG domain.

---

