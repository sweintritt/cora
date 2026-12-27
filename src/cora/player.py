import logging
import os
import threading

import vlc

logger = logging.getLogger(__name__)


class Player:

    def __init__(self):
        # turn of vlc output
        os.environ["VLC_VERBOSE"] = str("-1")
        self.player = None
        self.play_thread = None
        self.metadata_thread = None
        self.playing = None
        self.timer = None
        self.playing_title = None

    def set_url(self, url, normalize: bool = False) -> None:
        logger.debug("url:" + url)
        options = []
        if normalize:
            # LibVLC 3's media player does not inherit --audio-filter.
            # Filter decoded PCM and play it locally without lossy re-encoding.
            options.append(":sout=#transcode{acodec=fl32,afilter=normvol}:display")
        self.player = vlc.MediaPlayer(url, *options)

    def play(self) -> None:
        self.play_thread = threading.Thread(target=self.player.play)
        self.play_thread.start()
        self.playing = threading.Event()
        self.metadata_thread = threading.Thread(target=self.check_metadata)
        self.metadata_thread.start()

    def check_metadata(self) -> None:
        while not self.playing.wait(5):
            logger.debug("checking stream metadata")
            meta = self.player.get_media().get_meta(12)  # vlc.Meta 12: 'NowPlaying',
            if meta != self.playing_title:
                logger.info(meta)
                self.playing_title = meta

    def stop(self) -> None:
        if self.playing is not None:
            self.playing.set()

        if self.player is not None:
            self.player.stop()

        if self.metadata_thread is not None:
            self.metadata_thread.join()

        if self.play_thread is not None:
            self.play_thread.join()
