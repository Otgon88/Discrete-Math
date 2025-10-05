# (1) 행렬 입력 기능

def read_matrix_from_stdin() -> list[list[float]]:
    print("[입력] 정수 n 을 입력하세요 (n×n 정방행렬): ", end="")
    n = int(input().strip())
    if n <= 0:
        raise ValueError("n 은 1 이상이어야 합니다.")
    print(f"[입력] {n}×{n} 행렬의 각 행을 공백으로 구분하여 입력하세요.")

    A: list[list[float]] = []
    for _ in range(n):
        row = [float(x) for x in input().replace(",", " ").split()]
        if len(row) != n:
            raise ValueError(f"각 행은 정확히 {n}개의 값이어야 합니다.")
        A.append(row)
    return A  # 2차원 리스트(리스트의 리스트)로 저장


# (2) 행렬식 이용 역행렬 계산

def determinant_via_elimination(A: list[list[float]]) -> float:
    # 부분 피벗팅을 이용한 가우스 소거법으로 행렬식 계산
    n = len(A)
    M = [r[:] for r in A]
    det, swaps = 1.0, 0
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[p][c]) < 1e-15:
            return 0.0
        if p != c:
            M[c], M[p] = M[p], M[c]
            swaps ^= 1
        pivot = M[c][c]
        det *= pivot
        for r in range(c + 1, n):
            f = M[r][c] / pivot
            for j in range(c, n):
                M[r][j] -= f * M[c][j]
    return -det if swaps else det


def cofactor_matrix(A: list[list[float]]) -> list[list[float]]:
    #  여인수(cofactor) 행렬 계산
    n = len(A)
    def minor(i, j):
        return [[A[r][c] for c in range(n) if c != j] for r in range(n) if r != i]
    C = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            sign = -1 if ((i + j) % 2) else 1
            C[i][j] = sign * determinant_via_elimination(minor(i, j))
    return C


def transpose(M: list[list[float]]) -> list[list[float]]:
    return [list(row) for row in zip(*M)]


def inverse_via_determinant(A: list[list[float]]) -> list[list[float]]:
    detA = determinant_via_elimination(A)
    if abs(detA) < 1e-15:
        raise ZeroDivisionError("역행렬이 존재하지 않습니다(det=0).")
    Adj = transpose(cofactor_matrix(A))
    n = len(A)
    return [[Adj[i][j] / detA for j in range(n)] for i in range(n)]


# (3) 가우스–조던 방식 역행렬 계산

def eye(n: int) -> list[list[float]]:
    I = [[0.0] * n for _ in range(n)]
    for i in range(n):
        I[i][i] = 1.0
    return I


def inverse_via_gauss_jordan(A: list[list[float]]) -> list[list[float]]:
    n = len(A)
    M = [r[:] for r in A]
    I = eye(n)
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[p][c]) < 1e-15:
            raise ZeroDivisionError("역행렬이 존재하지 않습니다(피벗=0).")
        if p != c:
            M[c], M[p] = M[p], M[c]
            I[c], I[p] = I[p], I[c]
        pivot = M[c][c]
        for j in range(n):
            M[c][j] /= pivot
            I[c][j] /= pivot
        for r in range(n):
            if r == c:
                continue
            f = M[r][c]
            if f != 0.0:
                for j in range(n):
                    M[r][j] -= f * M[c][j]
                    I[r][j] -= f * I[c][j]
    return I



# (4) 결과 출력 및 비교 기능

def format_matrix(A, width=10, prec=6):
    return "\n".join(" ".join(f"{x:{width}.{prec}g}" for x in row) for row in A)


def max_abs_diff(A, B):
    return max(abs(A[i][j] - B[i][j]) for i in range(len(A)) for j in range(len(A)))


def main_interactive():
    try:
        A = read_matrix_from_stdin()
    except Exception as e:
        print("[오류] 입력 실패:", e)
        return

    print("\n[입력 행렬 A]")
    print(format_matrix(A))

    # 행렬식/수반행렬 방식
    try:
        inv_det = inverse_via_determinant(A)
        print("\n[(2) 행렬식/수반행렬 방식 역행렬]")
        print(format_matrix(inv_det))
    except Exception as e:
        print("\n[(2) 행렬식/수반행렬 방식] 오류:", e)
        inv_det = None

    # 가우스–조던 방식
    try:
        inv_gj = inverse_via_gauss_jordan(A)
        print("\n[(3) 가우스–조던 방식 역행렬]")
        print(format_matrix(inv_gj))
    except Exception as e:
        print("\n[(3) 가우스–조던 방식] 오류:", e)
        inv_gj = None

    # 동일성 비교
    if inv_det is not None and inv_gj is not None:
        mad = max_abs_diff(inv_det, inv_gj)
        print(f"\n[(4) 동일성 비교] 최대절대차 = {mad:.3e}")
        print("→ 수치적으로 동일" if mad < 1e-8 else "→ 미세 차이 존재(부동소수 오차 가능)")
    else:
        print("\n[(4) 동일성 비교] 한 방식 실패로 비교 불가")

# 프로그램 실행 시작점

if __name__ == "__main__":
    main_interactive()
