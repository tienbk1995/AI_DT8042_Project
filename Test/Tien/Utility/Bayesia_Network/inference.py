P_B = 0.001
P_E = 0.002

# P(Alarm = True | Burglary, Earthquake)
P_A = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001
}

# P(John calls = True | Alarm)
P_J = {
    True: 0.90,
    False: 0.05
}

# P(Mary calls = True | Alarm)
P_M = {
    True: 0.70,
    False: 0.01
}

def probability_of_calls(burglary):
    result = 0.0

    for earthquake in [True, False]:

        p_e = P_E if earthquake else 1 - P_E

        for alarm in [True, False]:

            p_alarm_true = P_A[(burglary, earthquake)]
            p_a = p_alarm_true if alarm else 1 - p_alarm_true

            p_j = P_J[alarm]
            p_m = P_M[alarm]

            result += p_e * p_a * p_j * p_m

    return result

p_b_and_calls = P_B * probability_of_calls(True)

p_not_b_and_calls = (
    (1 - P_B) * probability_of_calls(False)
)

normalization = p_b_and_calls + p_not_b_and_calls

p_b_given_calls = p_b_and_calls / normalization
p_not_b_given_calls = p_not_b_and_calls / normalization

print("P(Burglary | both calls):", p_b_given_calls)
print("P(No burglary | both calls):", p_not_b_given_calls)