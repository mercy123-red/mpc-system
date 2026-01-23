import random
from sympy import nextprime
from functools import reduce

# 拉格朗日插值法，用于重构秘密
def lagrange_interpolation(x, points, p):
    def _lambda(i):
        xi, _ = points[i]
        result = 1
        for j, (xj, _) in enumerate(points):
            if i != j:
                result *= (x - xj) * pow(xi - xj, -1, p)
                result %= p
        return result

    return sum(y * _lambda(i) for i, (_, y) in enumerate(points)) % p


# 生成随机多项式并生成分片
def generate_shares(secret, num_shares, threshold, p, g):
    # 自动选择合适的素数 p
    #p = find_large_prime(secret)

    # 生成一个随机的 (threshold-1) 次多项式
    coeffs = [secret] + [random.randint(0, p - 1) for _ in range(threshold - 1)]

    # 计算每个分享的值 (i, f(i))
    #coeffs = [101, 978, 856]
    #print(coeffs)
    shares = [[i, sum(coeff * (i ** exp) for exp, coeff in enumerate(coeffs)) ]
              for i in range(1, num_shares + 1)]
    verify = [pow(g, coeff, p) for coeff in coeffs]
    return shares, verify


# 使用分片重构秘密
def reconstruct_secret(shares, p):
    return lagrange_interpolation(0, shares, p)


if __name__ == "__main__":
    #secret = int(input("请输入秘密: "))
    #num_shares = int(input("请输入要生成的分片数量: "))
    #threshold = int(input("请输入重构秘密的最低门限值: "))
    secret1 = 101
    num_shares = 3
    threshold = 3

    # 生成分片
    shares1, verify1 = generate_shares(secret1, num_shares, threshold, 1009, 17)
    print(f"生成的分片: {shares1}")
    print(verify1)
    print(pow(17, 436, 1009))
    print(pow(17,5481,1009))
    c1=pow(17, 101, 1009)
    c2=pow(17, 978, 1009)
    c3=pow(17, 856, 1009)
    print((c1*pow(c2,2,1009)*pow(c3,4,1009))%1009)
    #print(pow(17, 556, 1009))
    #c0=180
    #c1=pow(649, 2, 1009)
    #c2 = pow(808, 4, 1009)
    #print((c1*c2*c0)% 1009)