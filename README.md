**Alpha‑Channel‑Attack**
Alpha‑Channel‑Attack (ACA, represented by AlphaDog) is a no‑box adversarial attack targeting computer vision and vision‑language models (VLMs) on RGBA/PNG images.

*Attack Workflow*
Prepare the target malicious RGB content which the attacker wants the model to perceive.
Assign proper alpha transparency values for each pixel.
Save as an RGBA PNG file. When opened by standard image viewers, alpha‑blending produces a benign‑looking image for humans.
When fed to vision‑language models or object detectors, models read unblended raw RGB and get deceived.

<img width="1056" height="831" alt="09e7be0870cbd7161709639fac8a0e92" src="https://github.com/user-attachments/assets/32dae8ef-2470-42cd-ac91-d52e4b6a0e4c" />
