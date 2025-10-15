


set_def = 10**9 + 1 # put a number out of the range

class LazySegTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        self.lazy = [[0, 'a'] for _ in range(4 * self.n)]
        self._build(arr, 1, 0, self.n - 1)

    def _merge(self, a, b):
        return a + b  # change to min(a, b) or max(a, b) for other operations

    def _build(self, arr, node, start, end):
        if start == end:
            self.tree[node] = arr[start]
        else:
            mid = (start + end) // 2
            self._build(arr, 2 * node, start, mid)
            self._build(arr, 2 * node + 1, mid + 1, end)
            self.tree[node] = self._merge(self.tree[2 * node], self.tree[2 * node + 1])

    def _apply(self, node, start, end, newstate):

        if newstate[1] == 's': # if the new state is set we replace the old one
            self.lazy[node] = newstate.copy()
            self.tree[node] = self.lazy[node][0] * (end - start + 1) # change to just add if it's min or max

        elif self.lazy[node][1] == 's': # if the new is add and the old is set we add to the set-value
            self.lazy[node][0] += newstate[0]
            self.tree[node] = self.lazy[node][0] * (end - start + 1) # change to just add if it's min or max

        else:
            self.lazy[node][0] += newstate[0] # if add to add we just add
            self.tree[node] += self.lazy[node][0] * (end - start + 1) # change to just add if it's min or max


    def _push(self, node, start, end):
        newstate = self.lazy[node]
        if (newstate[0] == 0 and newstate[1] == 'a') or (newstate[0] == set_def and newstate[1] == 's') or start == end: return
        mid = (start + end) // 2
        self._apply(node * 2, start, mid, newstate)
        self._apply(node * 2+1, mid+1, end, newstate)
        self.lazy[node] = [0, 'a'] # back to defult


    def range_add(self, start, end, val):
        return self._range_add( 1, 0, self.n - 1, start, end, [val, 'a'])

    def _range_add(self, node, l, r, start, end, val):
        if r < start or end < l:
            return
        if l >= start and r <= end:
            self._apply(node, l, r, val)
            return
        self._push(node, l, r)
        mid = (l + r) // 2
        self._range_add(node*2, l, mid, start, end, val)
        self._range_add(node*2 + 1, mid+1, r, start, end, val)
        self.tree[node] = self.tree[node*2] + self.tree[node*2 + 1] #change to min or max etc...
    

    def range_set(self, start, end, val):
        return self._range_add( 1, 0, self.n - 1, start, end, [val, 's'])

    def _range_set(self, node, l, r, start, end, val):
        if r < start or end < l:
            return
        if l >= start and r <= end:
            self._apply(node, l, r, val)
            return
        self._push(node, l, r)
        mid = (l + r) // 2
        self._range_set(node*2, l, mid, start, end, val)
        self._range_set(node*2 + 1, mid+1, r, start, end, val)
        self.tree[node] = self.tree[node*2] + self.tree[node*2 + 1] #change to min or max etc...
    
    
    def range_query(self, start, end):
        return self._range_query( 1, 0, self.n - 1, start, end)

    def _range_query(self, node, l, r, start, end):
        if end < l or start > r: 
            return 0 # change to ma ba3raf sara7a if min bas not zero akeed
        if start <= l and end >= r:
            return self.tree[node]
        self._push(node, l, r)
        mid = (l+r) // 2
        # ===================== change ta7et to min or max ========================
        return self._range_query(node*2, l, mid, start, end) + self._range_query(node*2 + 1, mid + 1, r, start, end)
