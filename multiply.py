import random
from typing import List, Tuple
from sympy import nextprime
from concurrent.futures import ProcessPoolExecutor


# 获取一个比max_value大的素数
def get_prime_larger_than(value: int) -> int:
    return nextprime(value)


# 生成秘密共享份额
def generate_shares(secret: int, num_shares: int, threshold: int, prime: int, g: int) -> List[Tuple[int, int]]:
    coeffs = [secret] + [random.randint(0, prime - 1) for _ in range(threshold - 1)]
    print(f"生成的多项式系数: {coeffs}")

    def polynomial(x: int) -> int:
        return sum(coeff * (x ** i) for i, coeff in enumerate(coeffs))

    verify = [pow(g, coeff, prime) for coeff in coeffs]
    shares = [(i, polynomial(i)) for i in range(1, num_shares + 1)]
    print(f"生成的共享份额: {shares}")
    return shares, verify


# 重构秘密
def reconstruct_secret(shares: List[Tuple[int, int]], prime: int) -> int:
    def lagrange_interpolation(x: int, shares: List[Tuple[int, int]], prime: int) -> int:
        total = 0
        for i, (xi, yi) in enumerate(shares):
            prod = 1
            for j, (xj, _) in enumerate(shares):
                if i != j:
                    prod *= (x - xj) * pow(xi - xj, -1, prime)
                    prod %= prime
            total += yi * prod
            total %= prime
            print(f"在插值中计算: x={xi}, y={yi}, prod={prod}, total={total}")  # 打印插值中间值
        return total

    return lagrange_interpolation(0, shares, prime)


# 局部计算：对每个方持有的份额进行乘法
def local_multiplication(share_x: Tuple[int, int], share_y: Tuple[int, int], prime: int) -> Tuple[int, int]:
    x, fx = share_x
    _, fy = share_y
    result = (x, (fx * fy) % prime)
    print(f"局部计算: {share_x} * {share_y} = {result}")  # 打印局部乘法结果
    return result


# 验证结果是否正确
def verify_result(x: int, y: int, mpc_result: int) -> bool:
    expected_result = x * y  # 直接计算乘法
    return expected_result == mpc_result


# 主函数：执行 MPC 乘法协议
def mpc_multiplication(x: int, y: int, num_shares: int, threshold: int) -> int:
    product = x * y
    #prime = get_prime_larger_than(product)  # 选择大于 x * y 的素数
    #print("选取的素数为",prime)
    prime =1009
    # 1. 秘密共享
    #shares_x = generate_shares(x, num_shares, threshold, prime)
    shares_x = [(1, 1119), (2, 3196), (3, 6241), (4, 10254), (5, 15235)]
    #shares_y = generate_shares(y, num_shares, threshold, prime)
    shares_y = [(1, 1526), (2, 4942), (3, 10268), (4, 17504), (5, 26650)]

    # 2. 局部计算（并行）
    with ProcessPoolExecutor() as executor:
        partial_results = list(executor.map(local_multiplication, shares_x, shares_y, [prime] * num_shares))

    # 打印局部计算结果
    print(f"所有局部计算结果: {partial_results}")

    # 3. 重构结果
    result = reconstruct_secret(partial_results, prime)

    return result


# 测试代码
if __name__ == "__main__":
    # 假设参与方的输入为 x = 666, y = 101
    x = 666
    y = 101
    num_shares = 5  # 共享份额的数量
    threshold = 3  # 阈值

    # 执行 MPC 乘法
    mpc_result = mpc_multiplication(x, y, num_shares, threshold)
    print(f"多方安全计算的乘法结果: {x} * {y} = {mpc_result}")

