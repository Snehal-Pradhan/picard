from picard.metadata import Metadata

from .common import (
    CommonTests,
    save_and_load_metadata,
    skipUnlessTestfile,
)


class LyricsDeletion:
    @skipUnlessTestfile
    def test_delete_one_translation(self):
        metadata = Metadata({'lyrics:eng:original': 'A', 'lyrics:spa:translation': 'B'})
        del metadata['lyrics:eng:original']
        loaded = save_and_load_metadata(self.format_registry, self.filename, metadata)
        self.assertEqual(loaded.getall('lyrics'), ['B'])

        del metadata['lyrics:spa:translation']
        loaded = save_and_load_metadata(self.format_registry, self.filename, metadata)
        self.assertEqual(loaded.getall('lyrics'), [])


class TestMP4Deletion(LyricsDeletion, CommonTests.BaseFileTestCase):
    testfile = 'test.m4a'


class TestASFDeletion(LyricsDeletion, CommonTests.BaseFileTestCase):
    testfile = 'test.asf'


class TestFLACDeletion(LyricsDeletion, CommonTests.BaseFileTestCase):
    testfile = 'test.flac'


class TestWMADeletion(LyricsDeletion, CommonTests.BaseFileTestCase):
    testfile = 'test.wma'
