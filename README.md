# algo-note

Personal notes and solutions for algorithm problems, mostly from LeetCode.

## Structure

Solutions are grouped by topic, following the order of the [代码随想录](https://programmercarl.com/algo/fundamentals/) roadmap. A problem on the roadmap goes in the folder of the topic that introduces it. A problem not on the roadmap goes by its LeetCode tags, and when it has several, by the technique the solution actually uses.

| Folder | Topic |
| --- | --- |
| `array/` | 数组 (including binary search and two pointers on arrays) |
| `linked_list/` | 链表 |
| `hash_table/` | 哈希表 |
| `string/` | 字符串 |
| `stack_queue/` | 栈与队列 (including priority queues) |
| `binary_tree/` | 二叉树 |
| `backtracking/` | 回溯算法 |
| `greedy/` | 贪心算法 |
| `dynamic_programming/` | 动态规划 |
| `monotonic_stack/` | 单调栈 |
| `graph/` | 图论 (KamaCoder `Kama<number>` problems and LeetCode graph search) |
| `math/` | Math, not on the roadmap |
| `bit_manipulation/` | Bit manipulation, not on the roadmap |
| `trie/` | Trie, not on the roadmap |
| `concurrency/` | LeetCode concurrency problems |

File names:

- `L<number>. <Title>.<ext>`: solution to a LeetCode problem, e.g. `dynamic_programming/L377. Combination Sum IV.cpp`
- `Kama<number>. <Title>.cpp`: solution to a KamaCoder (卡码网) problem

Other files:

- `Atemplate.cpp`: starting template for new C++ solutions
- `data_structures/`: shared definitions (`TreeNode`, `ListNode`, common headers) included by every C++ solution

## Languages

Mainly C++

## Usage

Each solution is a standalone file. Build from the repository root with `-I .` so `#include "data_structures/structures.hpp"` resolves.

Most solutions are copied from LeetCode as submitted and have no `main`, so they can be checked but not run:

    g++ -std=c++20 -I . -fsyntax-only "dynamic_programming/L377. Combination Sum IV.cpp"

Files that do have a `main`, such as the `concurrency/` practice files, can be built and run:

    g++ -std=c++20 -O2 -pthread -I . "concurrency/L1188. Design Bounded Blocking Queue.cpp" -o bbq && ./bbq
    