# Core neural network architectures (MLP, CNN, LSTM, transformer, autoencoder)

*Family: [Neural networks and graph learning](README.md) · 14 entries · maturity: mature · researched 2026-12-03*

The standard building blocks that most neural models are made from.

**Uses:** Classifying images with convolutions; Modelling sequences and sensor signals; Compressing data or spotting anomalies; Generating new samples; Understanding what a downloaded model is made of

## State of play

These designs are implemented in every major framework. Small versions train on a laptop; what matters is matching the design to the shape of the data.

## What's still missing

These are methods, not pretrained models.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Autoencoder](#autoencoder) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Convolutional neural network (CNN)](#convolutional-neural-network-cnn) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Diffusion model](#diffusion-model) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Gated recurrent unit (GRU)](#gated-recurrent-unit-gru) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Generative adversarial network (GAN)](#generative-adversarial-network-gan) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Hopfield network](#hopfield-network) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Long short-term memory (LSTM)](#long-short-term-memory-lstm) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Mixture of experts](#mixture-of-experts) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Multilayer perceptron (MLP)](#multilayer-perceptron-mlp) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Recurrent neural network (RNN)](#recurrent-neural-network-rnn) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Residual network (ResNet)](#residual-network-resnet) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Transformer](#transformer) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [U-Net](#u-net) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Variational autoencoder (VAE)](#variational-autoencoder-vae) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |

## Entries

### Autoencoder

**classical-method** · by classic method · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · maintained

- **What it does:** A neural network that learns from unlabeled data by training an encoder to compress inputs into a lower-dimensional code and a decoder to reconstruct the input from that code. The codes serve as embeddings for other machine learning algorithms.
- **Good at:** Learns compact representations for dimensionality reduction without labels, and has variants for specific goals: sparse, denoising and contractive for classification features, and variational for generating new data. It is also applied to anomaly detection and feature detection, and deep versions compress better than shallow or linear ones.
- **Weak at:** If the code is as large as the input or the model has too much capacity, it can learn the identity function and become useless. A single-layer linear autoencoder learns the same subspace as PCA, so it adds little over PCA, and deep versions depend on regularization and training strategy.
- **What people say:** Users ask how to build LSTM autoencoders that compress a sequence into a fixed-size vector. Other questions include a Keras error where a model receives two input tensors instead of one, the choice of binary cross-entropy as a reconstruction loss, and why a numpy implementation of sparse autoencoder backpropagation runs slower than the MATLAB version.
- **Links:** [Home](https://en.wikipedia.org/wiki/Autoencoder)
- **Discussion:** [1](https://stackoverflow.com/questions/44647258) · [2](https://stackoverflow.com/questions/61586981) · [3](https://stackoverflow.com/questions/52441877) · [4](https://stackoverflow.com/questions/18516605)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9518982) · [2](https://news.ycombinator.com/item?id=9314495) · [3](https://news.ycombinator.com/item?id=9302761) · [4](https://news.ycombinator.com/item?id=9248240)

### Convolutional neural network (CNN)

**classical-method** · by classic method · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 1980 · maintained

- **What it does:** A feedforward neural network architecture that learns its own filters (kernels) by sliding them over input data to produce feature maps, usually followed by pooling and fully connected layers. It is applied to images, video, audio, text and time series.
- **Good at:** Shared filter weights over small receptive fields need far fewer parameters than fully connected layers, which allows deeper networks and needs little hand-engineered preprocessing. It is the long-standing standard for computer vision and image processing tasks such as classification, segmentation and medical imaging.
- **Weak at:** In some vision tasks it has been displaced by transformer architectures. Each convolutional neuron sees only a local region, so capturing wide context requires stacking many layers or using dilation.
- **What people say:** One commenter reports using a convolutional network in a Kaggle diabetic retinopathy challenge after a few months of learning to implement one. Another notes that CNNs are translation-invariant but not rotation-invariant, so a rotated image can change the prediction.
- **Links:** [Home](https://en.wikipedia.org/wiki/Convolutional_neural_network)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9960015) · [2](https://news.ycombinator.com/item?id=9750133)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9973006) · [2](https://news.ycombinator.com/item?id=9952991) · [3](https://news.ycombinator.com/item?id=9951902) · [4](https://news.ycombinator.com/item?id=9916748)

### Diffusion model

**classical-method** · by various · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2015-03 · maintained

- **What it does:** A class of generative models that learn to reverse a gradual noising process: a forward process adds Gaussian noise to data, and a neural network (the backbone, typically a U-net or transformer) learns to denoise step by step. New samples are generated by starting from random noise and iteratively denoising it.
- **Good at:** Generating new data that follows the training distribution, mainly for images: denoising, inpainting, super-resolution, image and video generation. They can be combined with text encoders and cross-attention for text-conditioned generation, as in Stable Diffusion and DALL-E, and have also been applied to text, sound and reinforcement learning.
- **Weak at:** Sampling is iterative, requiring many network evaluations, so generation is slower than single-pass generators such as GANs or VAEs. Training and running image-scale diffusion models can also be heavy on a single machine.
- **What people say:** One commenter reports that a brand graphic produced headlessly in Blender looked far better than diffusion-model output for their purpose, though the graphic was deliberately non-photorealistic.
- **Links:** [Home](https://en.wikipedia.org/wiki/Diffusion_model)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50819159)

### Gated recurrent unit (GRU)

**classical-method** · by Cho et al. · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2014 · maintained

- **What it does:** A gating mechanism for recurrent neural networks, introduced in 2014 by Kyunghyun Cho et al., that uses update and reset gates to decide which features of the hidden state to keep or overwrite. It resembles an LSTM but has no separate context vector or output gate.
- **Good at:** Uses fewer parameters than an LSTM while performing similarly on polyphonic music modeling, speech signal modeling and natural language processing. It also comes in simplified variants such as the minimal gated unit and the light GRU.
- **Weak at:** It is not consistently better than an LSTM, and which gated unit works best depends on the task. As a recurrent model it processes sequences step by step, so for long-range dependencies and parallel training a transformer is usually the better choice.
- **What people say:** Commenters describe the GRU as a simpler gated alternative to the LSTM with fewer gates. One cited music study found LSTM outputs more musically plausible than GRU outputs, and one commenter notes GRU-based response generators were part of a conversational chatbot system.
- **Links:** [Home](https://en.wikipedia.org/wiki/Gated_recurrent_unit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9770307) · [2](https://news.ycombinator.com/item?id=38150202) · [3](https://news.ycombinator.com/item?id=14526946)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=16650350) · [2](https://news.ycombinator.com/item?id=23461679)

### Generative adversarial network (GAN)

**classical-method** · by Goodfellow et al. · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2014-06 · maintained

- **What it does:** A generative adversarial network trains two neural networks against each other in a zero-sum game: a generator that produces candidate samples from random latent input, and a discriminator that judges whether samples are real or generated. It learns to produce new data with the same statistics as its training set, such as realistic-looking photographs.
- **Good at:** Generates a complete sample in a single pass and places no restriction on the type of function the networks use. It learns without labels, since the generator is trained only to fool the discriminator, and it has also proved useful for semi-supervised, supervised and reinforcement learning.
- **Weak at:** Training is unstable, since gradient descent often fails to reach equilibrium and the game can collapse. It is prone to mode collapse, where the generator covers only part of the data, and to vanishing gradients when the discriminator gets too strong. As an implicit model it gives no likelihood and no way to find the latent code for a given sample, which flow-based models do provide.
- **What people say:** Several threads report DCGAN-style models that produce poor output or collapse on MNIST, even after common stabilisation tricks. One TensorFlow thread asks how to restore only some variables when the generator and discriminator are trained with separate optimisers.
- **Links:** [Home](https://en.wikipedia.org/wiki/Generative_adversarial_network)
- **Discussion:** [1](https://stackoverflow.com/questions/60421475) · [2](https://stackoverflow.com/questions/41621071)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50392291) · [2](https://news.ycombinator.com/item?id=50242848) · [3](https://news.ycombinator.com/item?id=49458980)

### Hopfield network

**classical-method** · by John Hopfield · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · maintained

- **What it does:** A recurrent network of binary threshold neurons with symmetric connections that works as a content-addressable (associative) memory. Patterns are stored with a Hebbian rule, and the network recalls them by updating its units until it settles into a local energy minimum.
- **Good at:** Recovers a complete stored pattern from a partial or noisy input, and its energy-function dynamics are well understood and converge to stable states. It can also be used for optimization by writing a cost function as the Hopfield energy.
- **Weak at:** Classical versions are rarely used in modern machine learning because of binary neurons, limited scalability and incompatibility with gradient-based learning. They can settle in spurious local minima, and optimization with them does not guarantee a solution, so modern Hopfield networks (dense associative memories) or other architectures are better for large memory capacity.
- **What people say:** Users ask how to implement the binary threshold activation of a Hopfield network in TensorFlow, since a hard threshold removes gradients and training fails with a no-gradients error. Another asks whether it can be built in Keras or TensorFlow at all.
- **Links:** [Home](https://en.wikipedia.org/wiki/Hopfield_network)
- **Discussion:** [1](https://stackoverflow.com/questions/37743574) · [2](https://stackoverflow.com/questions/44395673)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9255758) · [2](https://news.ycombinator.com/item?id=9171227) · [3](https://news.ycombinator.com/item?id=9170293) · [4](https://news.ycombinator.com/item?id=9169953)

### Long short-term memory (LSTM)

**classical-method** · by Hochreiter and Schmidhuber · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 1997 · maintained

- **What it does:** LSTM is a recurrent neural network architecture whose units have a memory cell and forget, input and output gates that control what information is kept, written and output over time. It is trained with backpropagation through time and designed to ease the vanishing gradient problem in sequence learning.
- **Good at:** It handles long-range dependencies in sequences and is relatively insensitive to gap length compared with plain RNNs and hidden Markov models. It has been applied to speech recognition, machine translation, time series and energy forecasting, and reinforcement learning tasks like robot control and video games.
- **Weak at:** Because they process steps sequentially, they are also harder to parallelize during training than Transformers.
- **What people say:** Commenters mention LSTMs for speech prosody prediction and for music generation. One cited music study reports LSTM outputs were more musically plausible than GRU outputs.
- **Links:** [Home](https://en.wikipedia.org/wiki/Long_short-term_memory)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9770307) · [2](https://news.ycombinator.com/item?id=9009111)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9711881)

### Mixture of experts

**classical-method** · by various · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · maintained

- **What it does:** Mixture of experts is an ensemble-style architecture in which several expert networks and a gating function split a problem into regions, and the gate's weights combine the experts' outputs. In deep learning it is used as a sparse layer where only a few experts are queried per input, a form of conditional computation.
- **Good at:** Lets very large models use fewer experts per input, so inference compute can stay lower even with many more parameters. Experts tend to specialize on local regions of the input space, and variants such as hierarchical gating, hard routing and shared experts adapt it to different problems.
- **Weak at:** Vanilla routing tends to leave some experts overused and others idle, so it needs load-balancing losses, capacity limits and handling of dropped tokens. All experts' parameters must still be held in memory, which makes it a poor fit for small single-machine setups, where a plain dense network is simpler.
- **What people say:** One commenter reports that a Qwen 35B-A3B mixture-of-experts model can run on modest hardware by keeping inactive experts in system RAM and loading only the active experts onto the GPU, at some cost in speed. Another says large MoE models are a reasonable choice for users with a lot of RAM.
- **Links:** [Home](https://en.wikipedia.org/wiki/Mixture_of_experts)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50818248) · [2](https://news.ycombinator.com/item?id=50783405)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50679408)

### Multilayer perceptron (MLP)

**classical-method** · by classic method · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 1958 · maintained

- **What it does:** A feedforward neural network of fully connected layers of neurons with nonlinear activation functions, trained with backpropagation and gradient descent variants. It has an input layer, one or more hidden layers and an output layer, and can handle data that is not linearly separable.
- **Good at:** Flexible for learning arbitrary input-output mappings, with output layers adaptable to regression, binary or multi-class classification. It is applicable across many domains and is the basis of deep learning.
- **Weak at:** Parameter count grows quickly with layer sizes because every neuron connects to every neuron in the next layer, so it is less practical for high-dimensional inputs like images, where convolutional networks fit better. Sigmoid hidden layers can suffer vanishing gradients, and deep MLPs can be hard to train.
- **What people say:** One commenter reports building a small multilayer perceptron of roughly 650 parameters for a binary classification task.
- **Links:** [Home](https://en.wikipedia.org/wiki/Multilayer_perceptron)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50352363)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9712005) · [2](https://news.ycombinator.com/item?id=8785862) · [3](https://news.ycombinator.com/item?id=8720837)

### Recurrent neural network (RNN)

**classical-method** · by classic method · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · maintained

- **What it does:** A neural network architecture for sequential data such as text, speech and time series. It feeds a hidden state (a form of memory) from one time step into the next, so it can capture temporal dependencies in a sequence.
- **Good at:** Handles ordered data where context from earlier steps matters, including speech recognition, handwriting recognition, language modeling and machine translation. Variants such as LSTM, GRU and bidirectional or stacked configurations extend it, and RNNs stay relevant where computational efficiency or real-time sequential processing is needed.
- **Weak at:** Plain RNNs suffer from vanishing gradients and struggle with long-range dependencies, which LSTM and GRU variants were built to address. They process steps one after another, so they parallelize poorly, and transformers have largely replaced them for many language tasks.
- **What people say:** One commenter, the author of a paper on RNN-generated music, reports that even LSTM variants were fragile when learning very long-timescale structure, and that a perturbed network could drift into a state it never recovered from.
- **Links:** [Home](https://en.wikipedia.org/wiki/Recurrent_neural_network)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9774442)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9995618) · [2](https://news.ycombinator.com/item?id=9800273)

### Residual network (ResNet)

**classical-method** · by Microsoft Research · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2015-12 · maintained

- **What it does:** ResNet is a deep learning architecture in which stacked layers learn residual functions relative to their inputs, using skip connections that add the input to the block output. It was developed in 2015 for image recognition and won that year's ImageNet challenge.
- **Good at:** Residual connections stabilize training and convergence of networks with hundreds of layers and ease the degradation problem seen when stacking many plain layers. The motif is widely reused, including in transformers, and comes in basic, bottleneck and pre-activation block variants.
- **Weak at:** Originally designed for computer vision, so it is not a general fit for sequence tasks by itself. Very deep versions are costly to train, and later variants such as Wide ResNet, ResNeXt and SE-ResNet reported improvements over the original design.
- **What people say:** Several threads are TensorFlow questions where a residual network is part of the code. Reported problems include an EagerTensor capture runtime error in a tf.data pipeline, an undefined channel dimension in a dilated residual network, and lower multi-GPU throughput than in MXNet.
- **Links:** [Home](https://en.wikipedia.org/wiki/Residual_neural_network)
- **Discussion:** [1](https://stackoverflow.com/questions/57968999) · [2](https://stackoverflow.com/questions/48264676) · [3](https://stackoverflow.com/questions/36047937)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50411120) · [2](https://news.ycombinator.com/item?id=46453920) · [3](https://news.ycombinator.com/item?id=47452081)

### Transformer

**classical-method** · by Google · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2017-06 · maintained

- **What it does:** A family of neural network architectures built on multi-head attention, where input such as text, images or audio is turned into tokens and embedding vectors, and each token is contextualized against the others in the context window. It was introduced in 2017 and underlies large language models such as GPTs.
- **Good at:** Computation can be parallelized across sequence positions during training, which is easier than with recurrent networks like LSTMs. It applies to many domains, including language, vision, audio, reinforcement learning and multimodal work, and supports pretraining followed by fine-tuning.
- **Weak at:** Standard self-attention has compute and memory costs that grow quadratically with sequence length. Large models usually need multiple GPUs or accelerators to train, and training can need stabilizing tricks such as learning-rate warmup.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://en.wikipedia.org/wiki/Transformer_%28deep_learning%29)

### U-Net

**classical-method** · by University of Freiburg · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2015-05 · maintained

- **What it does:** A convolutional neural network for image segmentation with a contracting path and a symmetric expansive path that forms a U shape. Skip connections concatenate high-resolution features from the contracting path into the upsampling layers, and the design is also used in diffusion models for denoising.
- **Good at:** Works with relatively few training images and produces precise, pixel-level segmentation, with fast inference on a GPU. It is widely used in biomedical imaging such as CT and MRI organ segmentation, and handles mixed input resolutions and large images via mirrored borders and overlapping tiles.
- **Weak at:** It is mainly suited to dense, pixel-wise prediction tasks and is not the right tool for plain image classification or non-image data. Its convolutional receptive field limits global context, so transformer-based segmentation models may do better when long-range relationships matter.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://en.wikipedia.org/wiki/U-Net)

### Variational autoencoder (VAE)

**classical-method** · by Kingma and Welling · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2013-12 · maintained

- **What it does:** A neural network architecture introduced by Kingma and Welling in 2013 in which an encoder maps each input to a distribution in a probabilistic latent space and a decoder maps latent points back to the input space. Encoder and decoder are trained together with the reparameterization trick, optimizing a reconstruction term plus a KL divergence term.
- **Good at:** Works as a generative model with amortized inference, so the same encoder parameters are reused across data points and latent codes are inferred quickly. Originally unsupervised, it has also been shown effective for semi-supervised and supervised learning, and variants such as β-VAE and conditional VAE adapt it to disentangled or label-conditioned representations.
- **Weak at:** The KL term can cause mode-seeking behaviour, and the Gaussian noise assumption on the output is a modelling choice that may not fit every kind of data. Generated samples from a plain VAE are often blurrier than those from adversarial or diffusion models.
- **What people say:** Commenters mention VAEs for anomaly detection, where an article's authors updated their write-up to describe a VAE-based architecture, and in one researcher's Poisson variational autoencoder with a recurrent encoder.
- **Links:** [Home](https://en.wikipedia.org/wiki/Variational_autoencoder)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47553809) · [2](https://news.ycombinator.com/item?id=46970296)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47473106)

## Where to watch

- r/MachineLearning
- r/learnmachinelearning
