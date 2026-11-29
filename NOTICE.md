# Attribution and rights

Original research, extraction/verification tools, and explanatory documentation in this repository are covered by the root MIT license.

Strata is a separate project maintained at https://github.com/Niko1221/Strata. The home-folder patch was prepared against upstream commit `8db8753d55850a1e36cf61db19faf8f08fa90f30`; its context retains upstream authorship and the accompanying upstream MIT license in `patches/STRATA-LICENSE`.

The historical Qwen experiments used an installed fork of Strata, [`sergqwer/strata-nvfp4`](https://github.com/sergqwer/strata-nvfp4) (engine 0.1.45.3 in the saved logs), with the Qwen3.8-Flash_Next_Q8_0 model package (name as given by the author). The DeepSeek experiments used the redistributed [`dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8`](https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8) package.

Historical results mention third-party models and services to identify the studied systems. Their names do not imply endorsement, current availability, or permission to redistribute their weights, inputs, or outputs. No model weights or third-party image collections are included.

Japanese text in the headroom inputs and the Stage 1 task file is the original synthetic test material. English documentation explains its role; translating the input would change the experiment.
