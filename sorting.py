"""Phase 2a - Parcel prioritisation using merge sort (stable, O(n log n))."""


def merge_sort(items, key):
    """Return a new list sorted by key(item). Stable merge sort."""
    if len(items) <= 1:
        return items
    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):   # <= keeps equal items in order
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def sort_parcels(parcels):
    """Earliest deadline first; for equal deadlines, higher value first."""
    return merge_sort(parcels, key=lambda p: (p.deadline, -p.value))
