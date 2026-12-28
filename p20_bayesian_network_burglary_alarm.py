from itertools import product

P_BURGLARY = {True: 0.001, False: 0.999}
P_EARTHQUAKE = {True: 0.002, False: 0.998}
P_ALARM_TRUE = {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001}
P_JOHN_TRUE = {True: 0.90, False: 0.05}
P_MARY_TRUE = {True: 0.70, False: 0.01}


def p_alarm(a, b, e):
    p = P_ALARM_TRUE[(b, e)]
    return p if a else 1 - p


def p_john(j, a):
    p = P_JOHN_TRUE[a]
    return p if j else 1 - p


def p_mary(m, a):
    p = P_MARY_TRUE[a]
    return p if m else 1 - p


def joint(b, e, a, j, m):
    return P_BURGLARY[b] * P_EARTHQUAKE[e] * p_alarm(a, b, e) * p_john(j, a) * p_mary(m, a)


VARIABLES = ["B", "E", "A", "J", "M"]


def probability(evidence):
    total = 0.0
    for values in product([True, False], repeat=5):
        world = dict(zip(VARIABLES, values))
        if all(world[k] == v for k, v in evidence.items()):
            total += joint(*values)
    return total


def conditional(query, evidence):
    return probability({**evidence, **query}) / probability(evidence)


if __name__ == "__main__":
    p = joint(b=False, e=False, a=True, j=True, m=True)
    print(f"P(J, M, A, not B, not E) = {p:.8f}")
    print(f"P(John calls) = {probability({'J': True}):.5f}")
    print(f"P(Alarm) = {probability({'A': True}):.5f}")
    print()
    print("Posterior probabilities of a burglary:")
    print(f"  P(B | A)          = {conditional({'B': True}, {'A': True}):.4f}")
    print(f"  P(B | J)          = {conditional({'B': True}, {'J': True}):.4f}")
    print(f"  P(B | J, M)       = {conditional({'B': True}, {'J': True, 'M': True}):.4f}")
    print(f"  P(B | J, not M)   = {conditional({'B': True}, {'J': True, 'M': False}):.4f}")
    print(f"  P(B | A, E)       = {conditional({'B': True}, {'A': True, 'E': True}):.4f}")
    print()
    print("Posterior probabilities of an earthquake:")
    print(f"  P(E | J, M)       = {conditional({'E': True}, {'J': True, 'M': True}):.4f}")
    print(f"  P(E | A, not B)   = {conditional({'E': True}, {'A': True, 'B': False}):.4f}")
    print()
    print("Full joint distribution check, sum over all worlds:",
          round(sum(joint(*v) for v in product([True, False], repeat=5)), 10))

# OUTPUT:
#
# P(J, M, A, not B, not E) = 0.00062811
# P(John calls) = 0.05214
# P(Alarm) = 0.00252
#
# Posterior probabilities of a burglary:
#   P(B | A)          = 0.3736
#   P(B | J)          = 0.0163
#   P(B | J, M)       = 0.2842
#   P(B | J, not M)   = 0.0051
#   P(B | A, E)       = 0.0033
#
# Posterior probabilities of an earthquake:
#   P(E | J, M)       = 0.1761
#   P(E | A, not B)   = 0.3676
#
# Full joint distribution check, sum over all worlds: 1.0
