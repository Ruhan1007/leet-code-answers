class Solution:
    def maskPII(self, s: str) -> str:
        if '@' in s:
            name, domain = s.split('@')
            name = name[0].lower() + '*****' + name[-1].lower()
            return name + '@' + domain.lower()
        else:
            digits = ''.join(ch for ch in s if ch.isdigit())
            last4 = digits[-4:]
            country_len = len(digits) - 10
            if country_len == 0:
                return f"***-***-{last4}"
            else:
                return f"+{'*' * country_len}-***-***-{last4}"