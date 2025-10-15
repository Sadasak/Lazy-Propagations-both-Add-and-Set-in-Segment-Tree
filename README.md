# Lazy Segment Tree (Add + Set)

This is a lazy segment tree that supports both **range add** and **range set** operations.  
It uses a `lazy` array to store both the value and the type of operation (`'a'` for add, `'s'` for set`).  
All operations use **zero-based indexing**.

---

### Functions

- `range_add(l, r, x)` → add `x` to all elements in range `[l, r]` inclusive
- `range_set(l, r, x)` → set all elements in range `[l, r]` inclusive to `x`
- `range_query(l, r)` → get the sum of range `[l, r]` inclusive

---

### Notes

- `set` always overrides any previous lazy operation  
- `add` combines with previous adds  
- Time complexity for all operations: **O(log n)**  
- Works for sum by default — can change `_merge` and `_apply` for min/max/etc.

---

### Example

```python
arr = [1, 2, 3, 4, 5]
st = LazySegTree(arr)

st.range_add(1, 3, 2)   # add 2 to indices [1..3]
st.range_set(2, 4, 7)   # set indices [2..4] to 7
print(st.range_query(0, 4))  # output -> total sum
