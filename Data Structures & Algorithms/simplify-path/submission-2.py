class Solution:
    def simplifyPath(self, path: str) -> str:
        paths = [part for part in path.split('/') if part]
        stack = []

        for subpath in paths:
            if subpath == '..':
                stack and stack.pop()
            elif subpath == '.':
                continue
            else:
                stack.append(subpath)

        return "/" + "/".join(stack)