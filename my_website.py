import streamlit as st

st.set_page_config(page_title="MyWeb", layout="wide")
with st.container():
    st.subheader("I am a tweenager who likes math and I will help you with trigonometry believe or not.")
    st.write("Lets get started!")
with st.container():
    st.write("---")
    left_column, right_column = st.columns(2)
    with left_column:
        st.header("Trigonometry is related to triangles.")
        st.write("In a triangle there are three sides the hypotenuse, the longest side of the triangle.Then we have the opposite which is opposite to the hypotenuse.Finally we have the adjacent which is adjacent to the hypotenuse.")
        st.write("In trigonometry we use the greek symbol theta, and theta looks like this ϴ it is used to represent an angle.")
        st.write("There are 3 main functions sine,cosine, and tangent.")
        st.write("sinϴ is opposite/hypotenuse, cosϴ is adjacent/hypotenuse, and tangent is opposite/adjacent.")
        st.write("Now we can solve problems with what we know the you first problem will be hard but you will be able to get it soon.")
        st.write("Now the first problem is the image on the bottom take a look at it see if you can solve it with our formulas.")
        image_url_2 = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRfBSprbeDfVHRlxqpVXumgMnO1vaOi51DwDcz-TSRAcg&s=10"
        st.image(image_url_2,caption="Here's our first problem",width=500)
        st.write("There are sides y and x for now let find y because finding x is more complex first lets start with x which is the hypotenuse.")
        st.write("Lets says that y = h and h stands for the hypotenuse since 2 is the opposite we use sinϴ = o/h, but if you notice something if you multiply both sides by h you get hsinϴ = o and if you divide both sides by sinϴ you get o/sinϴ = h")
        st.write("Now since we know that ϴ = 5 degrees and the opposite is 2 we can do 2/sin5 = h, now since calculating sin requires a calculator on the right I put a trigonometry calculator click that link for a trigonometry calculator and type sin(5) to get the answer.") 
    with right_column:
        image_url = "https://tse4.mm.bing.net/th/id/OIP.O5CBXlDvA4AyPF3SmflIBQHaDk?r=0&pid=Api&h=220&P=0"
        st.image(image_url,caption="Here is the visual of a triangle showing hypotenuse,adjacent,and the opposite side.",width=750)
        st.write("[Click For Trig Calculator](https://www.calculator.net/scientific-calculator.html)")
