
import streamlit as st

st.title("The Mean Machine")
st.subheader("Statistical Data Analyzer")

st.write("Enter numbers separated by commas.")

user_input = st.text_input("Your numbers", placeholder="10, 20, 30, 40, 50")

def calculate_mean(numbers):
    return sum(numbers) / len(numbers)

def calculate_median(numbers):
    numbers = sorted(numbers)
    middle = len(numbers) // 2

    if len(numbers) % 2 == 0:
        return (numbers[middle - 1] + numbers[middle]) / 2
    else:
        return numbers[middle]

def calculate_variance(numbers, mean):
    total = 0

    for number in numbers:
        total += (number - mean) ** 2

    return total / len(numbers)

if st.button("Analyze"):
    try:
        numbers = [float(x.strip()) for x in user_input.split(",")]

        mean = calculate_mean(numbers)
        median = calculate_median(numbers)
        variance = calculate_variance(numbers, mean)

        st.success("Analysis completed!")

        st.metric("Mean", round(mean, 2))
        st.metric("Median", round(median, 2))
        st.metric("Variance", round(variance, 2))

        st.write("Smallest number:", min(numbers))
        st.write("Largest number:", max(numbers))

    except ValueError:
        st.error("Please enter valid numbers separated by commas.")

    except ZeroDivisionError:
        st.error("Please enter at least one number.")
