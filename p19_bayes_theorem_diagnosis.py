def bayes_diagnosis(prior, sensitivity, false_positive_rate):
    specificity = 1 - false_positive_rate
    p_positive = sensitivity * prior + false_positive_rate * (1 - prior)
    p_negative = 1 - p_positive
    posterior_given_positive = sensitivity * prior / p_positive
    posterior_given_negative = (1 - sensitivity) * prior / p_negative
    return {
        "P(D)": prior,
        "P(not D)": 1 - prior,
        "P(+|D)": sensitivity,
        "P(+|not D)": false_positive_rate,
        "P(-|D)": 1 - sensitivity,
        "P(-|not D)": specificity,
        "P(+)": p_positive,
        "P(-)": p_negative,
        "P(D|+)": posterior_given_positive,
        "P(D|-)": posterior_given_negative,
        "P(not D|+)": 1 - posterior_given_positive,
    }


def sequential_update(prior, sensitivity, false_positive_rate, tests):
    belief = prior
    history = [belief]
    for outcome in tests:
        if outcome:
            numerator = sensitivity * belief
            denominator = sensitivity * belief + false_positive_rate * (1 - belief)
        else:
            numerator = (1 - sensitivity) * belief
            denominator = (1 - sensitivity) * belief + (1 - false_positive_rate) * (1 - belief)
        belief = numerator / denominator
        history.append(belief)
    return history


if __name__ == "__main__":
    result = bayes_diagnosis(prior=0.01, sensitivity=0.95, false_positive_rate=0.05)
    print("Scenario: disease prevalence 1%, test sensitivity 95%, false positive rate 5%")
    for name, value in result.items():
        print(f"  {name:12s} = {value:.4f}")
    print()
    print(f"A positive test means only a {result['P(D|+)'] * 100:.2f}% chance of actually having the disease")
    print(f"A negative test leaves a {result['P(D|-)'] * 100:.3f}% chance of having the disease")
    print()
    print("Belief after repeated positive tests:")
    for step, belief in enumerate(sequential_update(0.01, 0.95, 0.05, [True, True, True])):
        print(f"  after {step} positive test(s): {belief:.4f}")

# OUTPUT:
#
# Scenario: disease prevalence 1%, test sensitivity 95%, false positive rate 5%
#   P(D)         = 0.0100
#   P(not D)     = 0.9900
#   P(+|D)       = 0.9500
#   P(+|not D)   = 0.0500
#   P(-|D)       = 0.0500
#   P(-|not D)   = 0.9500
#   P(+)         = 0.0590
#   P(-)         = 0.9410
#   P(D|+)       = 0.1610
#   P(D|-)       = 0.0005
#   P(not D|+)   = 0.8390
#
# A positive test means only a 16.10% chance of actually having the disease
# A negative test leaves a 0.053% chance of having the disease
#
# Belief after repeated positive tests:
#   after 0 positive test(s): 0.0100
#   after 1 positive test(s): 0.1610
#   after 2 positive test(s): 0.7848
#   after 3 positive test(s): 0.9858
