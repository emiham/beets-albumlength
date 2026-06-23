from beets.dbcore import types
from beets.library import Album
from beets.plugins import BeetsPlugin


class AlbumLength(BeetsPlugin):
    album_types = {"length": types.DurationType()}

    def __init__(self):
        super().__init__()
        self.album_template_fields["length"] = self._sum_lengths

    def _sum_lengths(self, album: Album):
        return round(sum(item.length for item in album.items()))
