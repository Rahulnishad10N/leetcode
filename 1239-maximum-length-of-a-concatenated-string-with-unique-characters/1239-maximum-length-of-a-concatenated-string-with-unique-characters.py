class Solution:
    def maxLength(self, arr: list[str]) -> int:
        n = len(arr)
        ans = 0

        def solve(i, st):
            nonlocal ans

            if i == n:
                ans = max(ans, len(st))
                return


            solve(i + 1, st)


            take = True

            for ch in arr[i]:
                if ch in st:
                    take = False
                    break


            if len(set(arr[i])) != len(arr[i]):
                take = False

            if take:

                for ch in arr[i]:
                    st.add(ch)

                solve(i + 1, st)


                for ch in arr[i]:
                    st.remove(ch)

        solve(0, set())
        return ans
        