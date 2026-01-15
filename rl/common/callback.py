"""
Training Callback for Model Checkpointing and Logging

This module implements a custom callback class for the PPO training loop.
The TrainAndLoggingCallback periodically saves model checkpoints during
training based on a specified frequency.

Features:
- Periodic model checkpoint saving
- Customizable save frequency
- Integration with stable-baselines3 training loop
- Support for distributed training logging

The callback is invoked at each training step and saves the model every
check_freq steps to enable resuming training and analyzing performance.
"""

import os
from stable_baselines3.common.callbacks import BaseCallback


class TrainAndLoggingCallback(BaseCallback):
    def __init__(self, check_freq, save_path, verbose=1):
        super(TrainAndLoggingCallback, self).__init__(verbose)
        self.check_freq = check_freq
        self.save_path = save_path

    def _init_callback(self):
        if self.save_path is not None:
            os.makedirs(self.save_path, exist_ok=True)

    def _on_step(self):
        if self.n_calls % self.check_freq == 0:
            model_path = os.path.join(self.save_path, f"model_{self.n_calls}")
            self.model.save(model_path)

        return True
