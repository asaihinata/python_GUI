from PIL.ImageFile import ImageFile

__all__ = ("_Photo",)


class _Photo:
    _img: ImageFile

    @property
    def size(self):
        return self._img.size

    def resize(self, size, resample=None, box=None, reducing_gap=None):
        self._img.resize(size, resample, box, reducing_gap)

    def save(self, fp, format=None):
        self._img.save(fp, format)
