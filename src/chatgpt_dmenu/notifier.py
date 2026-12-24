import logging
import os
import shutil
import subprocess
import tempfile

from chatgpt_dmenu.config_loader import ConfigLoader

logger = logging.getLogger(__name__)


class Notifier:
    """
    Manages user notifications and output display using a terminal + Neovim.

    Args:
        config (ConfigLoader): Configuration loader to get terminal command.
    """

    def __init__(self, config: ConfigLoader) -> None:
        self.terminal: str = str(config.get("terminal", "alacritty"))
        if os.environ.get("WAYLAND_DISPLAY"):
            # The terminal in the configuration can be an X11 program (st)
            self.terminal = os.environ.get("TERMINAL") or self.terminal

    def popup(self, text: str) -> None:
        """
        Opens a temporary file in Neovim inside a terminal window.

        Args:
            text (str): Text to display.
        """
        logger.info("Opening Neovim popup with response...")
        with tempfile.NamedTemporaryFile(
            delete=False, suffix=".txt", mode="w", encoding="utf-8"
        ) as tmp:
            tmp.write(text)
            tmp_path = tmp.name

        # A new session: in dwl, the terminal does not get the access to the
        # clipboard and the menu that this program has.
        subprocess.Popen(
            [self.terminal, "-e", "nvim", tmp_path], start_new_session=True
        )

    @staticmethod
    def notify(summary: str, body: str) -> None:
        """
        Sends a desktop notification.

        Args:
            summary (str): Notification title.
            body (str): Notification body text.
        """
        notify_send = shutil.which("notify-send") or "notify-send"
        subprocess.run([notify_send, summary, body], check=False)
