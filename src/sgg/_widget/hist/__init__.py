__all__ = ("_Hist",)


class _Hist:
    @property
    def n(self):
        return self._graph[0]

    @property
    def bin(self):
        return self._graph[1]

    @property
    def patches(self):
        return self._graph[2]
