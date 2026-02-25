import sys
import argparse

def hello():
    print("Hello, Python 新手！")
    print("Python version:", sys.version.splitlines()[0])

def word_count(path, top=10):
    from collections import Counter


    with open(path, 'r', encoding='utf-8') as f:
        text = f.read().lower()
    words = [w.strip(".,!?;:\"'()[]") for w in text.split() if w.strip()]
    c = Counter(words)
    for word, count in c.most_common(top):
        print(f"{word}: {count}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='示例：打印版本或统计词频')
    parser.add_argument('--file', '-f', help='要统计的文本文件路径')
    parser.add_argument('--top', '-t', type=int, default=10, help='显示前 N 个词')
    args = parser.parse_args()

    hello()
    if args.file:
        print('\nTop', args.top, 'words:')
        word_count(args.file, args.top)
