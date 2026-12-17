
from typing import Protocol, TypeVar, Generic


class FrequencyNode(Protocol):
    frequency: int


T = TypeVar("T", bound=FrequencyNode)


class MinHeap(Generic[T]):

    def __init__(self, nodes: list[T] | None = None):
        self._heap = nodes.copy() if nodes is not None else []

        self._heapify()

    @property
    def is_empty(self) -> bool:
        return len(self._heap) == 0

    def __len__(self) -> int:
        return len(self._heap)

    def peek(self) -> T:
        if self.is_empty:
            raise IndexError("Heap is empty")

        return self._heap[0]

    def push(self, node: T) -> None:
        self._heap.append(node)

        self._sift_up(len(self._heap) - 1)

    def pop(self) -> T:
        if self.is_empty:
            raise IndexError("Heap is empty")

        minimum = self._heap[0]
        last_node = self._heap.pop()

        if not self.is_empty:
            self._heap[0] = last_node
            self._sift_down(0)

        return minimum

    def _sift_up(self, index: int) -> None:
        while index > 0:
            parent_index = (index - 1) // 2

            if self._heap[index].frequency >= self._heap[parent_index].frequency:
                break

            self._heap[index], self._heap[parent_index] = (
                self._heap[parent_index],
                self._heap[index]
            )

            index = parent_index

    def _sift_down(self, index: int) -> None:
        size = len(self._heap)

        while True:
            smallest = index

            left_child = 2 * index + 1
            right_child = 2 * index + 2

            if (
                left_child < size
                and self._heap[left_child].frequency
                < self._heap[smallest].frequency
            ):
                smallest = left_child

            if (
                right_child < size
                and self._heap[right_child].frequency
                < self._heap[smallest].frequency
            ):
                smallest = right_child

            if smallest == index:
                break

            self._heap[index], self._heap[smallest] = (
                self._heap[smallest],
                self._heap[index]
            )

            index = smallest

    def _heapify(self) -> None:
        last_parent = len(self._heap) // 2 - 1

        for index in range(last_parent, -1, -1):
            self._sift_down(index)
