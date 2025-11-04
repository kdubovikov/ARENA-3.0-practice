from typing import Optional


class SnapshotArray:
    def __init__(self, length):
        self._length = length
        self._snapshots = [[] for _ in range(length)]
        self._curr_snap_id = 0

    def get(self, index: int, snap_id: int):
        value = self._search_snapshot(index, snap_id)
        return value if value is not None else 0

    def set(self, index: int, val: int):
        self._check_index(index)
        self._snapshots[index].append((self._curr_snap_id, val))
        print(self._snapshots)

    def snap(self) -> int:
        old_snap_id = self._curr_snap_id
        self._curr_snap_id += 1
        return old_snap_id

    def _check_index(self, index: int):
        assert 0 <= index <= self._length

    def _search_snapshot(self, index: int, snap_id: int) -> Optional[int]:
        snap_array = self._snapshots[index]

        def binsearch(sa: list[tuple[int, int]], id: int, largest_snap_value: int):
            if len(sa) == 0:
                return None, largest_snap_value

            if len(sa) == 1:
                if sa[0][0] <= id:
                    return sa[0][1], sa[0][1]
                else:
                    return None, largest_snap_value

            middle = len(sa) // 2
            if sa[middle][0] > snap_id:
                return binsearch(sa[:middle], id, largest_snap_value)
            elif sa[middle][0] < snap_id:
                return binsearch(
                    sa[middle + 1 :], id, max(largest_snap_value, sa[middle][1])
                )
            else:
                return sa[middle][1], largest_snap_value

        sval, lsval = binsearch(snap_array, snap_id, 0)
        return sval if sval is not None else lsval


snap_array = SnapshotArray(3)
snap_array.set(0, 5)
sid = snap_array.snap()
snap_array.set(0, 6)
print(snap_array.get(0, 0))
print(snap_array.get(0, 6))
print(sid, snap_array.get(0, sid))
