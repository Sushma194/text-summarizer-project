from fuzzywuzzy import fuzz

def get_accuracy(original, summary):

    score = fuzz.token_set_ratio(
        original,
        summary
    )

    return score