name = "Anchit"
age = 26
is_male = True

print(name, age, is_male)

friends = [
    "Ayush", "Ankita", "Ankit", "Komal"
]

print(friends)

friends.append("Alfa")

print(len(friends), friends)


# def <name of the function>(<parameter>: <data type>) -> <output data type>
def classify_confidence(score: float) -> str:
    if score >= 0.90:
        return "High"

    if score >= 0.70:
        return "Medium"

    return "Low"

result = classify_confidence(0.85)

print(result)

