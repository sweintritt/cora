import unittest
from unittest.mock import Mock, patch

from cora.settings import Settings
from cora.stations import Stations, serialize_urls

# Keep the test suite runnable without requests or a VLC installation.
with patch.dict('sys.modules', requests=Mock(), vlc=Mock()):
    from cora import commands, player


class PlayTests(unittest.TestCase):

    def setUp(self):
        self.enterContext(patch.dict('os.environ'))
        self.vlc = self.enterContext(patch.object(player, 'vlc'))
        self.stations = Stations()
        self.stations.open(':memory:')
        self.addCleanup(self.stations.close)
        self.urls = ['https://example.org/one', 'https://example.org/two']
        self.stations.cursor.execute(
            "INSERT INTO stations VALUES (?, ?, ?, ?, ?, ?, ?)",
            ('Morning Jazz', 'test', 'jazz', '', '', '', serialize_urls(self.urls)),
        )
        self.settings = Settings()
        self.settings.user(connection=self.stations.connection)

    def play(self, *arguments):
        args = commands.add_commands().parse_args(['play', *arguments])
        radio = player.Player()
        with patch('builtins.input', return_value=''), patch.object(radio, 'play') as play:
            args.func(args, self.stations, self.settings, radio)
        play.assert_called_once_with()

    def test_play_uses_regular_player_by_default(self):
        self.play('1')
        self.vlc.MediaPlayer.assert_called_once_with(self.urls[0])

    def test_normalize_uses_selected_url(self):
        self.play('--normalize', '1', '1')
        self.vlc.MediaPlayer.assert_called_once_with(
            self.urls[1], ':sout=#transcode{acodec=fl32,afilter=normvol}:display')

    def test_normalize_after_station_keywords(self):
        self.play('morning', 'jazz', '--normalize')
        self.vlc.MediaPlayer.assert_called_once_with(
            self.urls[0], ':sout=#transcode{acodec=fl32,afilter=normvol}:display')

    def test_play_last_reuses_station_but_not_normalization(self):
        self.play('--normalize', '1')
        self.vlc.MediaPlayer.reset_mock()
        self.play('last')
        self.vlc.MediaPlayer.assert_called_once_with(self.urls[0])

    def test_normalize_random_station_uses_full_url(self):
        self.play('--normalize', 'random')
        self.vlc.MediaPlayer.assert_called_once_with(
            self.urls[0], ':sout=#transcode{acodec=fl32,afilter=normvol}:display')

    def test_random_station_on_empty_database(self):
        self.stations.delete_all()
        self.assertIsNone(self.stations.get_random())
