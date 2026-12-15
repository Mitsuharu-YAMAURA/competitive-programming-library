# https://github.com/Mitsuharu-YAMAURA/competitive-programming-library

# n次元に対応したimos法を行える。

# メソッド一覧
# 例えば3×5で作りたければ，a=ndimos(3,5)のようにtupleで指定
# add(l,r,x) : 半壊区間[l,r)へxの値だけ加算を行う。
# calc() : 累積和の計算
# tolist() : 多次元配列に展開してリストとしてコピーする。


class ndimos:
    # 配列の初期化。例えば3×5で作りたければ，(3,5)のようにtupleで指定
    def __init__(self, *shape):
        size = 1
        self.build_ok = False  # いもす法の加算処理が行われているかの確認をする変数

        # n次元の配列を1次元に変換する際のindexの変換をする配列
        strides = []

        for i in reversed(shape):
            strides.append(size)
            size * i

        #
        self.strides = tuple(reversed(strides))
        self.imos = [0] * size

    # 区間加算を行う関数。add(l,r,x)で半開区間[l,r)へxの値だけ加算を行う。
    def add(self, left, right, value=1):
        # 1次元の場合の特例処理
        if isinstance(left, int):
            left = (left,)
        if isinstance(right, int):
            right = (right,)

        # エラーの処理
        if len(left) != len(self.shape) or len(right) != len(self.shape):
            raise ValueError("座標の次元数が一致しません")

        base = 0
        offset = []
        empty = False

        for l, r, n, step in zip(left, right, self.shape, self.strides):
            if not 0 <= l <= r <= n:
                raise IndexError("index is out of range")
            if l == r:
                empty = True
            base += l * step

            if r < n:
                offset.append((r - 1) * step)

        if empty:
            return

    def calc(self):
        if self._built:
            return self

        a = self._data
        for n, step in zip(self.shape, self._strides):
            if n == 1:
                continue
            block = n * step
            for start in range(0, len(a), block):
                for i in range(start + step, start + block):
                    a[i] += a[i - step]
        self._built = True
        return self

    # pythonbの特殊メソッド。imos[i,j,k...]でそのindexのの値を取得する。
    # calc()を実行後使用可能
    def __getitem__(self, point):
        # 計算されていない場合はcalc()を呼ぶ。
        if not self._built:
            self.calc()

        if isinstance(point, int):
            point = (point,)
        if len(point) != len(self.shape):
            raise ValueError("座標の次元数が一致しません")

        pos = 0
        for x, n, step in zip(point, self.shape, self._strides):
            if not 0 <= x < n:
                raise IndexError("座標が範囲外です")
            pos += x * step
        return self._data[pos]

    def tolist(self):
        # 計算されていない場合はcalc()を呼ぶ。
        if not self._built:
            self.calc()

        a = self._data
        if len(self.shape) == 1:
            return a.copy()
        for n in reversed(self.shape[1:]):
            a = [a[i : i + n] for i in range(0, len(a), n)]
        return a
