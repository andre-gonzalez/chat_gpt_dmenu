import logging
import os
import shutil
import subprocess

logger = logging.getLogger(__name__)


class Clipboard:
    """Handles clipboard interaction using xclip, or wl-clipboard in Wayland."""

    def __init__(self) -> None:
        if os.environ.get("WAYLAND_DISPLAY"):
            self.get_command = ["wl-paste", "--no-newline"]
            self.set_command = ["wl-copy"]
        else:
            self.get_command = ["xclip", "-selection", "clipboard", "-o"]
            self.set_command = ["xclip", "-selection", "clipboard"]
        for tool in (self.get_command[0], self.set_command[0]):
            if shutil.which(tool) is None:
                msg = f"{tool} not found in PATH"
                raise FileNotFoundError(msg)

    def get(self) -> str:
        """Gets the current clipboard contents."""
        logger.debug("Reading from clipboard...")
        result = subprocess.run(
            self.get_command,
            stdout=subprocess.PIPE,
            check=False,
        )
        return result.stdout.decode()

    def set(self, text: str) -> None:
        """
        Sets the clipboard contents.

        Args:
            text (str): Text to copy to clipboard.
        """
        logger.debug("Writing to clipboard...")
        subprocess.run(self.set_command, input=text.encode(), check=False)
