"""简单的加法计算器（学习用）"""

def add(a, b):
    """返回 a + b 的结果"""
    return a + b

def subtract(a, b):
    """返回 a - b 的结果"""
    # BUG: 减法实现错了，应该是 a - b，写成了 a + b
    return a + b

def main():
    print("=== 简易计算器 ===")
    x = 10
    y = 3
    print(f"{x} + {y} = {add(x, y)}")
    print(f"{x} - {y} = {subtract(x, y)}")

if __name__ == "__main__":
    main()
