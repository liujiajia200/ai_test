def compare_str_length(s1, s2):
    """比较两个字符串的长度

    Args:
        s1: 第一个字符串
        s2: 第二个字符串

    Returns:
        int: 正数表示 s1 更长，负数表示 s2 更长，0 表示长度相等
    """
    return len(s1) - len(s2)


if __name__ == "__main__":
    a = "hello"
    b = "world!"
    result = compare_str_length(a, b)
    if result > 0:
        print(f'"{a}" 比 "{b}" 长 {result} 个字符')
    elif result < 0:
        print(f'"{a}" 比 "{b}" 短 {-result} 个字符')
    else:
        print(f'"{a}" 和 "{b}" 长度相等')
