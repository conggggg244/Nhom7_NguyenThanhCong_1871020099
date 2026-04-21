import sys
import os
# Thêm thư mục chứa maps vào sys.path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)
from maps.maze_basic import maze as basic_maze
from maps.maze_hard import maze as hard_maze
from bfs_solver import bfs
from dfs_solver import dfs

if __name__ == "__main__":
    print("\n========== BẢN ĐỒ CƠ BẢN ==========")
    print(">>> CHẠY THUẬT TOÁN BFS:")
    bfs(basic_maze)
    
    print("\n>>> CHẠY THUẬT TOÁN DFS:")
    dfs(basic_maze)
    
    print("\n========== BẢN ĐỒ KHÓ (10x10) ==========")
    print(">>> CHẠY THUẬT TOÁN BFS:")
    bfs(hard_maze)
    
    print("\n>>> CHẠY THUẬT TOÁN DFS:")
    dfs(hard_maze)