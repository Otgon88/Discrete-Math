A = [1, 2, 3, 4, 5]
N = 5

# 출력 편의 함수
def print_matrix(R, title):
    print(f"\n▶ {title}")
    for row in R:
        print(" ".join(map(str, row)))

def tf(b):
    return "참" if b else "거짓"

# 1. 관계행렬 입력
def read_matrix():
    print("5×5 관계행렬을 입력하세요 (0 또는 1):")
    R = []
    for i in range(N):
        row = list(map(int, input(f"{i+1}행: ").split()))
        R.append(row)
    return R

# 2. 반사·대칭·추이 판별 기능
def is_reflexive(R):
    return all(R[i][i] == 1 for i in range(N))

def is_symmetric(R):
    return all(R[i][j] == R[j][i] for i in range(N) for j in range(N))

def is_transitive(R):
    for i in range(N):
        for j in range(N):
            if R[i][j] == 1:
                for k in range(N):
                    if R[j][k] == 1 and R[i][k] == 0:
                        return False
    return True

# 3. 동치류 계산 기능
def equivalence_class(R, x):
    idx = x - 1
    return [A[j] for j in range(N) if R[idx][j] == 1]

# 4. 폐포 기능
def reflexive_closure(R):
    Rc = [row[:] for row in R]
    for i in range(N):
        Rc[i][i] = 1
    return Rc

def symmetric_closure(R):
    Rc = [row[:] for row in R]
    for i in range(N):
        for j in range(N):
            if R[i][j] == 1:
                Rc[j][i] = 1
    return Rc

def transitive_closure(R):
    Rc = [row[:] for row in R]
    for i in range(N):
        for j in range(N):
            if Rc[i][j] == 1:
                for k in range(N):
                    if Rc[j][k] == 1:
                        Rc[i][k] = 1
    return Rc

def main():
    R = read_matrix()
    print_matrix(R, "입력된 관계행렬")

    # 성질 판별
    r1 = is_reflexive(R)
    r2 = is_symmetric(R)
    r3 = is_transitive(R)

    print(f"\n반사성: {tf(r1)}")
    print(f"대칭성: {tf(r2)}")
    print(f"추이성: {tf(r3)}")

    # 동치 관계 여부
    if r1 and r2 and r3:
        print("\n▶ 이 관계는 동치 관계입니다.")
        for x in A:
            print(f"[{x}] 의 동치류 → {equivalence_class(R, x)}")
        return

    # 동치가 아닐 경우 폐포 적용
    print("\n▶ 동치 관계가 아님 → 폐포 적용")

    Rc1 = reflexive_closure(R)
    print_matrix(R, "반사 폐포 전")
    print_matrix(Rc1, "반사 폐포 후")

    Rc2 = symmetric_closure(Rc1)
    print_matrix(Rc1, "대칭 폐포 전")
    print_matrix(Rc2, "대칭 폐포 후")

    Rc3 = transitive_closure(Rc2)
    print_matrix(Rc2, "추이 폐포 전")
    print_matrix(Rc3, "추이 폐포 후")

    # 최종 판정
    print("\n▶ 폐포 적용 후 최종 판정")
    print(f"반사성: {tf(is_reflexive(Rc3))}")
    print(f"대칭성: {tf(is_symmetric(Rc3))}")
    print(f"추이성: {tf(is_transitive(Rc3))}")

    if is_reflexive(Rc3) and is_symmetric(Rc3) and is_transitive(Rc3):
        print("\n▶ 최종적으로 동치 관계입니다.")
        for x in A:
            print(f"[{x}] 의 동치류 → {equivalence_class(Rc3, x)}")

if __name__ == "__main__":
    main()
