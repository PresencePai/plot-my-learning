"""Year 7 to Year 10 Mathematics skills, authored after Foundation to Year 6."""
from math_skill_lib import block

# ===================== YEAR 7 =====================

block('AC9M7A01', 7, 'Algebra', [
    ('Identify variables in an everyday formula',
     'Recognise letters that stand for quantities in an everyday formula.',
     'In A = l × w, l and w are the length and width.',
     ['AC9M6A02.3', 'AC9M6M02.2']),
    ('Write an everyday formula with variables',
     'Write a simple everyday rule as a formula using variables.',
     'Cost = 4 × number of tickets.',
     ['AC9M7A01.1']),
    ('Substitute values into a formula',
     'Substitute numbers into a formula to find an unknown value.',
     'If A = l × w, l = 6 and w = 4, then A = 24.',
     ['AC9M7A01.2', 'AC9M5N06.1']),
])

block('AC9M7A02', 7, 'Algebra', [
    ('Write an algebraic expression from a description',
     'Write an expression using constants, variables and operations.',
     '“Five more than n” is n + 5.',
     ['AC9M7A01.1', 'AC9M6A02.1']),
    ('Use brackets in an algebraic expression',
     'Use brackets to show the order of operations in an expression.',
     '“Three times the sum of n and 4” is 3(n + 4).',
     ['AC9M7A02.1']),
    ('Interpret an algebraic expression in words',
     'Translate an algebraic expression back into everyday language.',
     '2n − 3 means double n, then subtract 3.',
     ['AC9M7A02.2']),
])

block('AC9M7A03', 7, 'Algebra', [
    ('Solve a one-step linear equation',
     'Solve a one-variable linear equation that needs one inverse operation.',
     'n + 7 = 15, so n = 8.',
     ['AC9M6A02.2', 'AC9M5A02.1']),
    ('Solve a two-step linear equation',
     'Solve a linear equation that needs two inverse operations.',
     '3n + 4 = 19, so n = 5.',
     ['AC9M7A03.1']),
    ('Verify a solution by substitution',
     'Substitute a solution back into the equation to check it.',
     'If n = 5, then 3 × 5 + 4 = 19, so the solution is correct.',
     ['AC9M7A03.2', 'PML.MATH.BRIDGE.equals']),
])

block('AC9M7A04', 7, 'Algebra', [
    ('Read a graph of authentic data',
     'Read values and trends from a graph of real data.',
     'The graph shows distance increasing as time increases.',
     ['AC9M5ST02.2', 'AC9M6SP02.1']),
    ('Describe how two variables are related',
     'Describe the relationship between two variables shown on a graph.',
     'As the number of hours increases, the cost increases.',
     ['AC9M7A04.1']),
    ('Interpret a graph in the original context',
     'Explain what a graphed relationship means in the real situation.',
     'The cyclist travelled farther in the second hour than in the first.',
     ['AC9M7A04.2']),
])

block('AC9M7A05', 7, 'Algebra', [
    ('Generate a table of values from a rule',
     'Make a table of values from a pattern rule or function rule.',
     'For y = 2x + 1, x = 1, 2, 3 gives y = 3, 5, 7.',
     ['AC9M6A01.3', 'AC9M7A02.1']),
    ('Plot a relationship on the Cartesian plane',
     'Plot points from a table of values on the Cartesian plane.',
     'Plot (1, 3), (2, 5) and (3, 7).',
     ['AC9M7A05.1', 'AC9M6SP02.2']),
    ('Describe a plotted relationship',
     'Describe the relationship shown by the plotted points.',
     'The points rise by 2 each time x increases by 1.',
     ['AC9M7A05.2', 'AC9M7A04.2']),
])

block('AC9M7A06', 7, 'Algebra', [
    ('Rearrange a formula with digital tools',
     'Use a digital tool to rearrange a formula so a chosen variable is the subject.',
     'From A = l × w, rearrange to l = A ÷ w.',
     ['AC9M7A01.3', 'AC9M5A01.1']),
    ('Substitute systematically changing values',
     'Change one variable at a time and record the effect on the result.',
     'Keep width 4 and let length be 3, 4, 5; area becomes 12, 16, 20.',
     ['AC9M7A06.1']),
    ('Describe the effect of changing a variable',
     'Describe how changing one variable affects the value of the formula.',
     'If the length doubles and the width stays the same, the area doubles.',
     ['AC9M7A06.2']),
])

block('AC9M7M01', 7, 'Measurement', [
    ('Calculate the area of a triangle',
     'Use the formula area = 1/2 × base × height for a triangle.',
     'A triangle with base 8 cm and height 5 cm has area 20 cm².',
     ['AC9M6M02.2', 'AC9M6N07.1']),
    ('Calculate the area of a parallelogram',
     'Use the formula area = base × height for a parallelogram.',
     'A parallelogram with base 9 cm and height 4 cm has area 36 cm².',
     ['AC9M7M01.1', 'AC9M6M02.2']),
    ('Solve a practical triangle or parallelogram area problem',
     'Solve a practical problem that needs the area of a triangle or parallelogram.',
     'A triangular sail with base 3 m and height 4 m has area 6 m².',
     ['AC9M7M01.2']),
])

block('AC9M7M02', 7, 'Measurement', [
    ('Calculate the volume of a rectangular prism',
     'Use volume = length × width × height for a rectangular prism.',
     'A 5 cm by 3 cm by 2 cm box has volume 30 cm³.',
     ['AC9M6M02.2']),
    ('Calculate the volume of a triangular prism',
     'Find the volume of a triangular prism as the area of the triangular base times the length.',
     'A prism with triangular base area 12 cm² and length 7 cm has volume 84 cm³.',
     ['AC9M7M02.1', 'AC9M7M01.1']),
    ('Solve a practical prism volume problem',
     'Solve a practical problem that needs the volume of a right prism.',
     'A tank 2 m by 1.5 m by 1 m holds 3 m³.',
     ['AC9M7M02.2', 'AC9M6M01.3']),
])

block('AC9M7M03', 7, 'Measurement', [
    ('Identify radius, diameter and circumference',
     'Identify the radius, diameter and circumference of a circle.',
     'The diameter is twice the radius.',
     ['AC9M5M02.1']),
    ('Describe pi as circumference divided by diameter',
     'Describe π as the ratio of a circle’s circumference to its diameter.',
     'For any circle, circumference ÷ diameter is π.',
     ['AC9M7M03.1']),
    ('Use the relationship between radius, diameter and circumference',
     'Use C = πd or C = 2πr to relate the features of a circle.',
     'A circle with diameter 10 cm has circumference about 31.4 cm.',
     ['AC9M7M03.2', 'AC9M6N06.1']),
])

block('AC9M7M04', 7, 'Measurement', [
    ('Identify corresponding angles',
     'Identify corresponding angles when a transversal crosses parallel lines.',
     'Corresponding angles are in matching positions and are equal.',
     ['AC9M6M04.4']),
    ('Identify alternate and co-interior angles',
     'Identify alternate and co-interior angles formed by a transversal and parallel lines.',
     'Alternate angles are equal; co-interior angles add to 180°.',
     ['AC9M7M04.1']),
    ('Find unknown angles with parallel-line reasons',
     'Find unknown angles and explain the parallel-line reason used.',
     'If a corresponding angle is 65°, the matching angle is 65°.',
     ['AC9M7M04.2']),
])

block('AC9M7M05', 7, 'Measurement', [
    ('Use the angle sum of a triangle',
     'Use the fact that the interior angles of a triangle add to 180°.',
     'If two angles are 50° and 60°, the third is 70°.',
     ['AC9M6M04.1']),
    ('Find the angle sum of a polygon',
     'Find the interior angle sum of a polygon by splitting it into triangles.',
     'A quadrilateral splits into 2 triangles, so its angle sum is 360°.',
     ['AC9M7M05.1']),
    ('Find an unknown angle in a triangle or polygon',
     'Find an unknown interior angle and explain the reasoning.',
     'In a regular hexagon each interior angle is 120°.',
     ['AC9M7M05.2']),
])

block('AC9M7M06', 7, 'Measurement', [
    ('Formulate a practical ratio problem',
     'Write a practical problem using a ratio.',
     'Mix paint in the ratio 2 : 3.',
     ['AC9M7N08.1']),
    ('Solve a ratio modelling problem',
     'Solve the ratio problem and interpret the result.',
     'If 2 parts red and 3 parts white make 10 L, there are 4 L red and 6 L white.',
     ['AC9M7M06.1', 'AC9M7N08.3']),
    ('Justify the representation used',
     'Explain why a ratio, table or diagram was a suitable representation.',
     'A ratio table shows each mixture amount clearly.',
     ['AC9M7M06.2']),
])

block('AC9M7N01', 7, 'Number', [
    ('Recognise perfect squares and their square roots',
     'Recognise perfect square numbers and find their square roots.',
     '√49 = 7 because 7 × 7 = 49.',
     ['AC9M6N02.2']),
    ('Use squares of numbers to solve a problem',
     'Use the square of a number to solve a problem.',
     'A square with side 9 cm has area 81 cm².',
     ['AC9M7N01.1', 'AC9M6M02.2']),
    ('Use square roots of perfect squares',
     'Use a square root to find a side length or solve a related problem.',
     'A square with area 64 cm² has side length 8 cm.',
     ['AC9M7N01.1']),
])

block('AC9M7N02', 7, 'Number', [
    ('Write a number as a product of primes',
     'Write a natural number as a product of prime factors.',
     '60 = 2 × 2 × 3 × 5.',
     ['AC9M6N02.1']),
    ('Write a prime factorisation with exponents',
     'Write repeated prime factors using exponent notation.',
     '60 = 2² × 3 × 5.',
     ['AC9M7N02.1']),
    ('Use prime factorisation to solve a problem',
     'Use prime factors to find an HCF, LCM or simplify a calculation.',
     'The HCF of 12 and 18 is 6.',
     ['AC9M7N02.2', 'AC9M5N02.4']),
])

block('AC9M7N03', 7, 'Number', [
    ('Write a number in expanded place-value form',
     'Write a natural number as a sum of place-value parts.',
     '4507 = 4000 + 500 + 7.',
     ['AC9M3N01.2']),
    ('Write place values as powers of 10',
     'Write expanded notation using powers of 10.',
     '4507 = 4 × 10³ + 5 × 10² + 7 × 10⁰.',
     ['AC9M7N03.1', 'AC9M4N05.3']),
    ('Interpret a number written with powers of 10',
     'Read a number written in expanded form with powers of 10.',
     '3 × 10⁴ + 2 × 10¹ = 30 020.',
     ['AC9M7N03.2']),
])

block('AC9M7N04', 7, 'Number', [
    ('Find equivalent forms of a rational number',
     'Write a rational number as an equivalent fraction, decimal or mixed numeral.',
     '3/4 = 0.75 = 75%.',
     ['AC9M6N03.1', 'AC9M5N04.3']),
    ('Place rational numbers on a number line',
     'Locate positive and negative rational numbers on a number line.',
     'Place −1/2 between −1 and 0.',
     ['AC9M7N04.1', 'AC9M6N01.2']),
    ('Compare rational numbers in different forms',
     'Compare rational numbers after writing them in a common form.',
     '0.6 is greater than 1/2 because 1/2 = 0.5.',
     ['AC9M7N04.2']),
])

block('AC9M7N05', 7, 'Number', [
    ('Round a decimal to a given accuracy',
     'Round a decimal to a stated number of decimal places or significant context.',
     '3.746 rounded to 2 decimal places is 3.75.',
     ['AC9M5N01.2']),
    ('Choose a suitable rounding for a context',
     'Choose a rounding that fits the practical context.',
     'A length of 2.46 m may be rounded to 2.5 m for a rough plan.',
     ['AC9M7N05.1']),
    ('Use rounding to check a solution',
     'Use rounding and estimation to check that a solution is reasonable.',
     '4.8 × 3.1 is about 5 × 3 = 15.',
     ['AC9M7N05.2', 'AC9M6N08.3']),
])

block('AC9M7N06', 7, 'Number', [
    ('Add and subtract positive fractions and decimals',
     'Add and subtract positive rational numbers written as fractions or decimals.',
     '2/3 + 0.5 = 2/3 + 1/2 = 7/6.',
     ['AC9M6N05.3', 'AC9M6N04.1']),
    ('Multiply positive fractions and decimals',
     'Multiply positive fractions, decimals and mixed numbers.',
     '2/3 × 3/4 = 1/2; 1.5 × 0.4 = 0.6.',
     ['AC9M7N06.1', 'AC9M6N07.1']),
    ('Divide positive fractions and decimals',
     'Divide positive fractions and decimals.',
     '3/4 ÷ 1/2 = 3/2; 2.4 ÷ 0.6 = 4.',
     ['AC9M7N06.2']),
    ('Solve a problem with the four operations on positive rationals',
     'Choose and use the four operations with fractions, decimals and percentages to solve a problem.',
     'A 1.5 m ribbon is cut into pieces of 0.25 m. There are 6 pieces.',
     ['AC9M7N06.3', 'AC9M6N07.2']),
])

block('AC9M7N07', 7, 'Number', [
    ('Compare and order integers',
     'Compare and order positive and negative integers.',
     '−8 < −3 < 0 < 5.',
     ['AC9M6N01.2']),
    ('Add integers',
     'Add integers, including combinations of positive and negative numbers.',
     '−6 + 4 = −2; −3 + (−5) = −8.',
     ['AC9M7N07.1']),
    ('Subtract integers',
     'Subtract integers, including subtracting a negative number.',
     '5 − (−3) = 8; −4 − 6 = −10.',
     ['AC9M7N07.2']),
    ('Solve a problem that uses integer addition or subtraction',
     'Solve a practical problem that needs integer addition or subtraction.',
     'The temperature rises from −4°C to 3°C, a rise of 7°C.',
     ['AC9M7N07.3']),
])

block('AC9M7N08', 7, 'Number', [
    ('Recognise and write a ratio',
     'Recognise a ratio as a comparison of two or more quantities.',
     'The ratio of red to blue counters is 2 : 5.',
     ['AC9M6N07.1', 'AC9M5N03.1']),
    ('Find equivalent ratios',
     'Find equivalent ratios by multiplying or dividing both parts by the same number.',
     '2 : 5 = 4 : 10 = 6 : 15.',
     ['AC9M7N08.1', 'AC9M4N03.1']),
    ('Solve a problem involving ratios',
     'Solve a problem by sharing or scaling a quantity in a given ratio.',
     'Share $40 in the ratio 3 : 5. The parts are $15 and $25.',
     ['AC9M7N08.2']),
])

block('AC9M7N09', 7, 'Number', [
    ('Formulate a problem with rational numbers or percentages',
     'Formulate a practical or financial problem that uses rational numbers or percentages.',
     'A $120 item is discounted by 15%.',
     ['AC9M6N09.1', 'AC9M7N06.4']),
    ('Choose a representation and calculation strategy',
     'Choose a representation and an efficient strategy, using a digital tool if needed.',
     '15% of 120 is 18, so the sale price is 102.',
     ['AC9M7N09.1']),
    ('Justify the solution in context',
     'Interpret the solution and justify the representation and method.',
     'The item costs $102 after the discount.',
     ['AC9M7N09.2', 'AC9M7N05.3']),
])

block('AC9M7P01', 7, 'Probability', [
    ('List the sample space of a single-stage event',
     'List all possible outcomes of a single-stage chance experiment.',
     'The sample space for a dice is {1, 2, 3, 4, 5, 6}.',
     ['AC9M5P01.1', 'AC9M6P01.2']),
    ('Assign probabilities to outcomes',
     'Assign a probability to each outcome of a single-stage event.',
     'Each face of a fair dice has probability 1/6.',
     ['AC9M7P01.1']),
    ('Predict a relative frequency',
     'Use a probability to predict how often an outcome should occur in repeated trials.',
     'In 60 rolls, a fair dice should show 6 about 10 times.',
     ['AC9M7P01.2', 'AC9M6P02.2']),
])

block('AC9M7P02', 7, 'Probability', [
    ('Run a simulation with a large number of trials',
     'Conduct a chance experiment or digital simulation with many trials.',
     'Simulate 500 spins of a spinner.',
     ['AC9M6P02.1', 'AC9M7P01.3']),
    ('Compare predicted and observed results',
     'Compare predicted probabilities with observed relative frequencies.',
     'The prediction was 50 heads in 100 tosses; the experiment gave 46.',
     ['AC9M7P02.1']),
    ('Explain differences between prediction and observation',
     'Explain why observed results can differ from predictions.',
     'Chance variation means 46 heads is still consistent with a fair coin.',
     ['AC9M7P02.2', 'AC9M6P02.3']),
])

block('AC9M7SP01', 7, 'Space', [
    ('Represent a 3D object in 2 dimensions',
     'Draw a 2D representation of a 3D object, such as a net, plan or elevation.',
     'Draw the front view of a rectangular prism.',
     ['AC9M6SP01.2', 'AC9M5SP01.2']),
    ('Compare different 2D representations',
     'Compare two representations of the same object.',
     'A net shows all faces; a front view shows only one face.',
     ['AC9M7SP01.1']),
    ('Discuss advantages and disadvantages of a representation',
     'Explain what a representation shows well and what it hides.',
     'A photograph looks realistic but does not show exact measurements.',
     ['AC9M7SP01.2']),
])

block('AC9M7SP02', 7, 'Space', [
    ('Classify triangles by sides and angles',
     'Classify triangles as equilateral, isosceles, scalene, acute, right or obtuse.',
     'A triangle with sides 5, 5 and 6 is isosceles.',
     ['AC9M7M05.1', 'AC9M2SP01.3']),
    ('Classify quadrilaterals by side and angle properties',
     'Classify quadrilaterals using parallel sides, equal sides and angles.',
     'A rhombus has 4 equal sides.',
     ['AC9M7SP02.1']),
    ('Reason about relationships between polygons',
     'Explain how one class of polygon is related to another.',
     'A square is a special rectangle and a special rhombus.',
     ['AC9M7SP02.2']),
])

block('AC9M7SP03', 7, 'Space', [
    ('Translate a set of points on the Cartesian plane',
     'Translate points by adding the same change to each coordinate.',
     'Translate (2, 3) by 4 right and 1 down to get (6, 2).',
     ['AC9M6SP02.3', 'AC9M5SP03.1']),
    ('Reflect a set of points in an axis',
     'Reflect points in the x-axis or y-axis.',
     'Reflect (3, −2) in the x-axis to get (3, 2).',
     ['AC9M7SP03.1', 'AC9M5SP03.2']),
    ('Rotate a set of points about a given point',
     'Rotate points about a given point, such as the origin.',
     'Rotate (2, 0) a quarter turn anticlockwise about the origin to get (0, 2).',
     ['AC9M7SP03.1', 'AC9M5SP03.3']),
])

block('AC9M7SP04', 7, 'Space', [
    ('Follow an algorithm that classifies shapes',
     'Follow a sequence of steps and decisions that sorts shapes by attributes.',
     'If a shape has 3 sides, classify it as a triangle.',
     ['AC9M6A03.1', 'AC9M7SP02.1']),
    ('Create a shape-classification algorithm',
     'Design an algorithm that classifies a set of shapes.',
     'Create steps that separate quadrilaterals by parallel sides.',
     ['AC9M7SP04.1']),
    ('Describe how the classification algorithm works',
     'Explain the decisions the algorithm uses and the classes it produces.',
     'The algorithm first checks the number of sides, then checks equal sides.',
     ['AC9M7SP04.2']),
])

block('AC9M7ST01', 7, 'Statistics', [
    ('Calculate range, median, mean and mode',
     'Calculate the range, median, mean and mode of a numerical data set.',
     'For 2, 3, 3, 7, 10 the median is 3, the mode is 3, the mean is 5 and the range is 8.',
     ['AC9M6ST01.2', 'AC9M7N06.4']),
    ('Choose a useful measure of centre',
     'Decide which measure of centre gives a useful insight for a data set.',
     'If one value is much larger than the others, the median may be more useful than the mean.',
     ['AC9M7ST01.1']),
    ('Justify a summary statistic in context',
     'Explain why a chosen summary statistic suits the data and the question.',
     'The median house price is useful because a few very expensive houses raise the mean.',
     ['AC9M7ST01.2']),
])

block('AC9M7ST02', 7, 'Statistics', [
    ('Create a stem-and-leaf plot',
     'Create a stem-and-leaf plot for a numerical data set.',
     'For 12, 15, 21, 22, 22 the stems are 1 and 2.',
     ['AC9M6ST01.3']),
    ('Describe shape, centre and spread',
     'Describe a distribution using shape, centre and spread, including outliers.',
     'The data are clustered around 20, with one outlier at 48.',
     ['AC9M7ST02.1', 'AC9M7ST01.1']),
    ('Compare two numerical distributions',
     'Compare two data sets using displays and summary statistics.',
     'Class A has a higher median and a smaller range than Class B.',
     ['AC9M7ST02.2']),
])

block('AC9M7ST03', 7, 'Statistics', [
    ('Plan an investigation with numerical data',
     'Plan an investigation that collects discrete or continuous numerical data.',
     'Measure the heights of plants after 3 weeks.',
     ['AC9M6ST03.1']),
    ('Analyse a distribution with summary statistics',
     'Analyse the data using shape and summary statistics.',
     'The mean height is 18 cm and the range is 7 cm.',
     ['AC9M7ST03.1', 'AC9M7ST02.2']),
    ('Report findings in terms of shape and summaries',
     'Report the investigation findings using shape, centre and spread.',
     'Most plants grew to about 18 cm, with little spread.',
     ['AC9M7ST03.2']),
])

# ===================== YEAR 8 =====================

block('AC9M8A01', 8, 'Algebra', [
    ('Expand a linear expression',
     'Expand a linear expression using the distributive property.',
     '3(x + 4) = 3x + 12.',
     ['AC9M7A02.2']),
    ('Simplify a linear expression by collecting like terms',
     'Simplify a linear expression by collecting like terms.',
     '5x + 3 − 2x + 1 = 3x + 4.',
     ['AC9M8A01.1', 'PML.MATH.BRIDGE.like-terms']),
    ('Factorise a linear expression',
     'Factorise a linear expression by taking out a common factor.',
     '6x + 9 = 3(2x + 3).',
     ['AC9M8A01.2', 'AC9M5N02.1']),
    ('Rearrange a linear expression using algebraic properties',
     'Rearrange or simplify an expression using associative, commutative, identity or inverse properties.',
     '2x + 3x = 5x by the distributive property in reverse.',
     ['AC9M8A01.3']),
])

block('AC9M8A02', 8, 'Algebra', [
    ('Graph a linear relation',
     'Graph a linear relation on the Cartesian plane, using a digital tool if helpful.',
     'Graph y = 2x − 1.',
     ['AC9M7A05.2', 'AC9M7A03.2']),
    ('Solve a linear equation algebraically',
     'Solve a linear equation, including equations with the unknown on both sides.',
     '3x + 4 = x + 10, so 2x = 6 and x = 3.',
     ['AC9M7A03.2', 'AC9M8A01.2']),
    ('Solve a one-variable linear inequality',
     'Solve a linear inequality and represent the solution.',
     '2x + 3 > 11, so x > 4.',
     ['AC9M8A02.2']),
    ('Verify a solution graphically or by substitution',
     'Check a solution by substitution or by reading a graph.',
     'If x = 3, then 3×3 + 4 = 13 and 3 + 10 = 13.',
     ['AC9M8A02.1', 'AC9M7A03.3']),
])

block('AC9M8A03', 8, 'Algebra', [
    ('Formulate a linear model for an applied problem',
     'Write a linear function or equation for an applied or financial situation.',
     'A taxi costs $4 plus $2 per kilometre: C = 4 + 2d.',
     ['AC9M8A02.2', 'AC9M7A01.2']),
    ('Solve the linear model',
     'Solve the linear model and find the required value.',
     'If C = 16, then 4 + 2d = 16, so d = 6.',
     ['AC9M8A03.1']),
    ('Interpret and review the linear model',
     'Interpret the solution in context and comment on whether the model is reasonable.',
     'A 6 km trip costs $16. The model ignores waiting time.',
     ['AC9M8A03.2']),
])

block('AC9M8A04', 8, 'Algebra', [
    ('Explore a linear function with a digital tool',
     'Use a digital tool to change a linear function and observe the graph or table.',
     'Change the coefficient of x in y = mx + 2 and watch the slope change.',
     ['AC9M8A02.1']),
    ('Make and test a conjecture about a linear relation',
     'Make a conjecture about a linear pattern and test it.',
     'I think increasing m makes the line steeper. Test m = 1 and m = 3.',
     ['AC9M8A04.1']),
    ('Generalise a pattern from linear experiments',
     'Generalise a pattern observed while experimenting with linear functions.',
     'The graph of y = mx + c crosses the y-axis at c.',
     ['AC9M8A04.2']),
])

block('AC9M8M01', 8, 'Measurement', [
    ('Find the perimeter of a composite shape',
     'Find the perimeter of an irregular or composite shape.',
     'Add the outer side lengths of an L-shaped path.',
     ['AC9M7M01.3', 'AC9M5M02.1']),
    ('Find the area of a composite shape',
     'Find the area of a composite shape by splitting it into simpler shapes.',
     'Split an L-shape into two rectangles and add the areas.',
     ['AC9M8M01.1', 'AC9M7M01.2']),
    ('Solve a practical composite-shape problem',
     'Solve a practical problem that needs the area or perimeter of a composite shape.',
     'Find the area of a garden made from a rectangle and a triangle.',
     ['AC9M8M01.2']),
])

block('AC9M8M02', 8, 'Measurement', [
    ('Calculate the volume of a right prism',
     'Calculate the volume of a right prism using the base area and height.',
     'A prism with base area 15 cm² and height 8 cm has volume 120 cm³.',
     ['AC9M7M02.2']),
    ('Convert between volume and capacity units',
     'Convert between cubic units and litres or millilitres.',
     '1 L = 1000 cm³.',
     ['AC9M8M02.1', 'AC9M6M01.2']),
    ('Solve a practical volume or capacity problem',
     'Solve a problem that needs volume or capacity of a right prism.',
     'A tank 50 cm by 40 cm by 30 cm holds 60 L.',
     ['AC9M8M02.2']),
])

block('AC9M8M03', 8, 'Measurement', [
    ('Calculate the circumference of a circle',
     'Use C = πd or C = 2πr to find a circumference.',
     'A circle with radius 5 cm has circumference about 31.4 cm.',
     ['AC9M7M03.3']),
    ('Calculate the area of a circle',
     'Use A = πr² to find the area of a circle.',
     'A circle with radius 5 cm has area about 78.5 cm².',
     ['AC9M8M03.1', 'AC9M7N01.2']),
    ('Solve a practical circle problem',
     'Solve a practical problem that needs circumference or area of a circle.',
     'A circular mat with radius 1.2 m has area about 4.5 m².',
     ['AC9M8M03.2']),
])

block('AC9M8M04', 8, 'Measurement', [
    ('Convert between 12-hour and 24-hour time in duration problems',
     'Use 12-hour and 24-hour times to find a duration.',
     'From 21:40 to 01:15 is 3 hours 35 minutes.',
     ['AC9M6M03.2']),
    ('Solve a duration problem across time zones',
     'Find a local time or duration when two places are in different time zones.',
     'If it is 3:00 pm in Perth and Sydney is 2 hours ahead, it is 5:00 pm in Sydney.',
     ['AC9M8M04.1']),
    ('Interpret a multi-zone timetable',
     'Use a timetable with more than one time zone to plan a journey or event.',
     'A flight leaves at 09:00 and arrives at 14:30 local time after a 2-hour time change.',
     ['AC9M8M04.2']),
])

block('AC9M8M05', 8, 'Measurement', [
    ('Recognise a rate as a comparison of different units',
     'Recognise a rate as a comparison of two quantities with different units.',
     '60 km per hour is a rate.',
     ['AC9M7N08.2']),
    ('Calculate a rate from two measurements',
     'Calculate a rate by dividing one quantity by the other.',
     '150 km in 3 hours is 50 km/h.',
     ['AC9M8M05.1', 'AC9M7N06.3']),
    ('Solve a problem using rates',
     'Solve a practical problem that uses a rate.',
     'At 50 km/h, a 125 km trip takes 2.5 hours.',
     ['AC9M8M05.2', 'PML.MATH.BRIDGE.unit-rate']),
])

block('AC9M8M06', 8, 'Measurement', [
    ('Identify the hypotenuse of a right-angled triangle',
     'Identify the hypotenuse as the side opposite the right angle.',
     'In a right triangle, the longest side is the hypotenuse.',
     ['AC9M7SP02.1', 'AC9M7M05.1']),
    ('Use Pythagoras to find a missing side',
     'Use a² + b² = c² to find a missing side of a right-angled triangle.',
     'If the legs are 3 and 4, the hypotenuse is 5.',
     ['AC9M8M06.1', 'AC9M7N01.3']),
    ('Solve a practical Pythagoras problem',
     'Solve a practical problem that needs Pythagoras’ theorem.',
     'A 5 m ladder reaches 4 m up a wall, so the foot is 3 m from the wall.',
     ['AC9M8M06.2']),
])

block('AC9M8M07', 8, 'Measurement', [
    ('Formulate a ratio or rate modelling problem',
     'Formulate a practical or financial problem using a ratio or rate.',
     'A phone plan costs $0.10 per minute.',
     ['AC9M8M05.3', 'AC9M7M06.2']),
    ('Solve the ratio or rate model',
     'Solve the model and find the required quantity.',
     '45 minutes costs $4.50.',
     ['AC9M8M07.1']),
    ('Review the appropriateness of the model',
     'Interpret the solution and comment on whether the model fits the situation.',
     'The model assumes every minute is charged; a flag-fall fee would change the cost.',
     ['AC9M8M07.2']),
])

block('AC9M8N01', 8, 'Number', [
    ('Recognise irrational square roots',
     'Recognise that square roots of non-square numbers are irrational.',
     '√2 is irrational.',
     ['AC9M7N01.1']),
    ('Recognise pi as an irrational number',
     'Recognise π as an irrational number used in circle measurements.',
     'π cannot be written exactly as a fraction.',
     ['AC9M8N01.1', 'AC9M7M03.2']),
    ('Use irrational numbers in applied contexts',
     'Use an irrational number in an applied calculation, often with a rounded value.',
     'A circle calculation may use π ≈ 3.14.',
     ['AC9M8N01.2', 'AC9M8M03.2']),
])

block('AC9M8N02', 8, 'Number', [
    ('Apply the product and quotient exponent laws',
     'Multiply or divide powers with the same base by adding or subtracting exponents.',
     '2³ × 2⁴ = 2⁷; 5⁶ ÷ 5² = 5⁴.',
     ['AC9M7N02.2']),
    ('Apply the power of a power law',
     'Raise a power to another power by multiplying exponents.',
     '(3²)⁴ = 3⁸.',
     ['AC9M8N02.1']),
    ('Use the zero exponent',
     'Use the rule that a non-zero number to the power 0 equals 1.',
     '7⁰ = 1.',
     ['AC9M8N02.2']),
])

block('AC9M8N03', 8, 'Number', [
    ('Recognise a terminating decimal',
     'Recognise a decimal that ends after a finite number of digits.',
     '1/4 = 0.25 is terminating.',
     ['AC9M7N04.1']),
    ('Recognise a recurring decimal',
     'Recognise a decimal that repeats a digit or block of digits.',
     '1/3 = 0.333… is recurring.',
     ['AC9M8N03.1']),
    ('Convert between fractions and terminating or recurring decimals',
     'Convert a fraction to a decimal and identify whether it terminates or recurs.',
     '2/11 = 0.1818…',
     ['AC9M8N03.2', 'AC9M7N06.3']),
])

block('AC9M8N04', 8, 'Number', [
    ('Multiply and divide integers',
     'Multiply and divide integers, including negative numbers.',
     '−6 × 4 = −24; −18 ÷ −3 = 6.',
     ['AC9M7N07.3']),
    ('Operate with negative fractions and decimals',
     'Add, subtract, multiply or divide rational numbers that may be negative.',
     '−1/2 + 3/4 = 1/4; −1.5 × 0.4 = −0.6.',
     ['AC9M8N04.1', 'AC9M7N06.3']),
    ('Choose an efficient strategy for rational-number operations',
     'Choose a mental, written or digital strategy for operations with integers and rationals.',
     'To calculate −3.2 × 5, first find 3.2 × 5 = 16, then apply the negative sign.',
     ['AC9M8N04.2']),
    ('Solve a problem with integer and rational operations',
     'Solve a problem that needs operations with integers and rational numbers.',
     'A temperature of −2.5°C falls by 1.5°C to −4.0°C.',
     ['AC9M8N04.3', 'AC9M7N07.4']),
])

block('AC9M8N05', 8, 'Number', [
    ('Formulate a rational-number or percentage problem',
     'Formulate a practical or financial problem involving rational numbers or percentages.',
     'A $250 item increases in price by 8%.',
     ['AC9M7N09.1', 'AC9M8N04.4']),
    ('Solve with an efficient strategy',
     'Solve the problem with an efficient strategy and a digital tool if needed.',
     '8% of 250 is 20, so the new price is 270.',
     ['AC9M8N05.1']),
    ('Review the solution in context',
     'Interpret the solution and review whether the method fits the situation.',
     'The new price is $270. Check that 8% of $250 is $20.',
     ['AC9M8N05.2', 'AC9M7N09.3']),
])

block('AC9M8P01', 8, 'Probability', [
    ('Identify complementary events',
     'Identify an event and its complement.',
     'The complement of “rolling an even number” is “rolling an odd number”.',
     ['AC9M7P01.2']),
    ('Use complementary probabilities that add to 1',
     'Use P(not A) = 1 − P(A).',
     'If P(rain) = 0.3, then P(no rain) = 0.7.',
     ['AC9M8P01.1']),
    ('Calculate a probability using the complement',
     'Find a probability by first finding the complementary probability.',
     'The chance of not drawing a red marble is 1 minus the chance of drawing red.',
     ['AC9M8P01.2']),
])

block('AC9M8P02', 8, 'Probability', [
    ('List combinations with a two-way table',
     'List outcomes of two events using a two-way table.',
     'A table of coin and dice results has 12 cells.',
     ['AC9M7P01.1']),
    ('List combinations with a tree diagram',
     'List outcomes of two events using a tree diagram.',
     'A tree for two coin tosses has 4 paths: HH, HT, TH, TT.',
     ['AC9M8P02.1']),
    ('Represent events with a Venn diagram',
     'Use a Venn diagram to show overlapping events.',
     'Students who play sport and students who play music can overlap.',
     ['AC9M8P02.1']),
    ('Find a probability from a table or diagram',
     'Use a two-way table, tree or Venn diagram to find the probability of a specific outcome.',
     'From a two-way table, 3 of 20 students play both sport and music, so the probability is 3/20.',
     ['AC9M8P02.2', 'AC9M8P02.3']),
])

block('AC9M8P03', 8, 'Probability', [
    ('Simulate a compound event',
     'Use repeated trials or a digital simulation to model a compound event.',
     'Simulate tossing two coins 200 times.',
     ['AC9M7P02.1', 'AC9M8P02.2']),
    ('Estimate a compound probability from simulation',
     'Use simulation results to estimate the probability of a compound event.',
     'Two heads appeared 48 times in 200 trials, about 0.24.',
     ['AC9M8P03.1']),
    ('Describe simulation results for a compound event',
     'Describe the simulation results and compare them with a theoretical probability if known.',
     'The theoretical probability of two heads is 0.25, close to the simulated 0.24.',
     ['AC9M8P03.2', 'AC9M8P02.4']),
])

block('AC9M8SP01', 8, 'Space', [
    ('Identify congruent triangles',
     'Identify congruent triangles using SSS, SAS, ASA or RHS conditions.',
     'Two triangles with three matching sides are congruent.',
     ['AC9M7SP02.1', 'AC9M7SP03.3']),
    ('Identify similar triangles',
     'Identify similar triangles using equal angles or proportional sides.',
     'Two triangles with the same angles are similar.',
     ['AC9M8SP01.1']),
    ('Explain congruence or similarity for other shapes',
     'Explain the conditions for other shapes to be congruent or similar, including after transformations.',
     'Two squares are similar if their corresponding sides are in the same ratio.',
     ['AC9M8SP01.2']),
])

block('AC9M8SP02', 8, 'Space', [
    ('Use congruent triangles to prove a quadrilateral property',
     'Use congruent triangles to establish a property of a quadrilateral.',
     'The diagonals of a rectangle are equal because they form congruent triangles.',
     ['AC9M8SP01.1', 'AC9M7SP02.2']),
    ('Use angle properties of quadrilaterals',
     'Use angle properties of parallelograms, rectangles, rhombi and kites.',
     'Opposite angles of a parallelogram are equal.',
     ['AC9M8SP02.1', 'AC9M7M05.2']),
    ('Solve a quadrilateral problem and explain the reasoning',
     'Find an unknown side or angle in a quadrilateral and explain the reason.',
     'If one angle of a parallelogram is 70°, the opposite angle is 70°.',
     ['AC9M8SP02.2']),
])

block('AC9M8SP03', 8, 'Space', [
    ('Describe a position in three dimensions',
     'Describe the position of an object in 3D space using everyday or directional language.',
     'The lamp is above the desk and to the left of the window.',
     ['AC9M7SP01.1', 'AC9M6SP02.2']),
    ('Use a three-dimensional coordinate system',
     'Locate a point with three coordinates (x, y, z).',
     'The point (2, 3, 4) is 2 units along x, 3 along y and 4 along z.',
     ['AC9M8SP03.1']),
    ('Use a digital tool to view a 3D position',
     'Use dynamic geometry software to view or move a point in 3D.',
     'Rotate the view to see that (2, 3, 4) sits above the xy-plane.',
     ['AC9M8SP03.2']),
])

block('AC9M8SP04', 8, 'Space', [
    ('Follow an algorithm that tests congruence or similarity',
     'Follow steps that decide whether shapes are congruent or similar.',
     'If corresponding sides are equal, the triangles are congruent.',
     ['AC9M7SP04.2', 'AC9M8SP01.2']),
    ('Create an algorithm for congruence or similarity',
     'Design an algorithm that identifies congruent or similar shapes.',
     'Create steps that first compare angles, then compare side ratios.',
     ['AC9M8SP04.1']),
    ('Test and describe the algorithm',
     'Test the algorithm on examples and describe how it works.',
     'The algorithm correctly marks two 3-4-5 triangles as similar.',
     ['AC9M8SP04.2']),
])

block('AC9M8ST01', 8, 'Statistics', [
    ('Distinguish census, sample, experiment and observation',
     'Identify whether data come from a census, sample, experiment or observation.',
     'Measuring every student in a class is a census of that class.',
     ['AC9M7ST03.1']),
    ('Explain practical issues in collecting data',
     'Explain practical issues such as cost, time, accuracy or access.',
     'A national census is expensive, so many studies use samples.',
     ['AC9M8ST01.1']),
    ('Choose a suitable data-collection technique',
     'Choose a collection method that fits the question and the constraints.',
     'To estimate plant height in a large park, measure a sample of plants.',
     ['AC9M8ST01.2']),
])

block('AC9M8ST02', 8, 'Statistics', [
    ('Distinguish random and non-random samples',
     'Distinguish a random sample from a non-random sample.',
     'Picking names from a hat is random; asking only friends is not.',
     ['AC9M8ST01.3']),
    ('Analyse data from a sample',
     'Analyse a distribution obtained from a sample of primary or secondary data.',
     'The sample mean travel time is 22 minutes.',
     ['AC9M8ST02.1', 'AC9M7ST02.3']),
    ('Report a sample analysis',
     'Report the analysis and mention that the data came from a sample.',
     'In this random sample, most students travelled 15 to 25 minutes.',
     ['AC9M8ST02.2']),
])

block('AC9M8ST03', 8, 'Statistics', [
    ('Compare samples of the same size',
     'Compare distributions or proportions from different random samples of the same size.',
     'Two samples of 20 may give different proportions of walkers.',
     ['AC9M8ST02.2']),
    ('Describe variation between samples',
     'Describe how sample results vary even when the samples come from the same population.',
     'One sample had 40% walkers and another had 55% walkers.',
     ['AC9M8ST03.1']),
    ('Describe the effect of sample size on variation',
     'Recognise that larger samples usually vary less from sample to sample.',
     'Samples of 100 usually give more stable proportions than samples of 10.',
     ['AC9M8ST03.2']),
])

block('AC9M8ST04', 8, 'Statistics', [
    ('Plan a sample investigation',
     'Plan an investigation that uses a sample to learn about a population.',
     'Plan a random sample of 40 students to estimate typical sleep time.',
     ['AC9M8ST02.1', 'AC9M7ST03.1']),
    ('Use ethical and fair methods',
     'Collect and use sample data in a fair and ethical way.',
     'Do not identify individual students in the report.',
     ['AC9M8ST04.1']),
    ('Make a cautious inference and acknowledge uncertainty',
     'Make an inference about the population and acknowledge uncertainty.',
     'The sample suggests typical sleep is about 8 hours, but another sample could differ.',
     ['AC9M8ST04.2', 'AC9M8ST03.2']),
])

# ===================== YEAR 9 =====================

block('AC9M9A01', 9, 'Algebra', [
    ('Apply exponent laws with integer exponents',
     'Apply exponent laws to numerical expressions that include negative exponents.',
     '2⁻³ = 1/8; 5² × 5⁻⁴ = 5⁻².',
     ['AC9M8N02.3', 'AC9M8N04.1']),
    ('Simplify expressions with variable exponents',
     'Simplify algebraic expressions that use exponent laws with variables.',
     'x³ × x⁴ = x⁷; (y²)³ = y⁶.',
     ['AC9M9A01.1', 'AC9M8A01.4']),
    ('Evaluate an expression with integer exponents',
     'Evaluate a numerical expression that uses positive, negative or zero exponents.',
     '3⁻² × 3⁴ = 3² = 9.',
     ['AC9M9A01.1']),
])

block('AC9M9A02', 9, 'Algebra', [
    ('Simplify an algebraic expression',
     'Simplify an algebraic expression by expanding and collecting like terms.',
     '2(x + 3) + 4x = 6x + 6.',
     ['AC9M8A01.2']),
    ('Expand a binomial product',
     'Expand a product of two binomials.',
     '(x + 3)(x + 5) = x² + 8x + 15.',
     ['AC9M9A02.1']),
    ('Factorise a monic quadratic',
     'Factorise a monic quadratic expression.',
     'x² + 7x + 12 = (x + 3)(x + 4).',
     ['AC9M9A02.2']),
])

block('AC9M9A03', 9, 'Algebra', [
    ('Find the gradient of a line segment',
     'Find the gradient of a line segment as rise over run.',
     'From (1, 2) to (4, 8), the gradient is 6/3 = 2.',
     ['AC9M8A02.1', 'AC9M7N06.3', 'PML.MATH.BRIDGE.gradient-rise-run']),
    ('Find the midpoint of a line interval',
     'Find the midpoint of the interval joining two points.',
     'The midpoint of (2, 4) and (6, 8) is (4, 6).',
     ['AC9M9A03.1', 'AC9M6SP02.2']),
    ('Find the distance between two points',
     'Find the distance between two points on the Cartesian plane.',
     'The distance from (0, 0) to (3, 4) is 5.',
     ['AC9M9A03.2', 'AC9M8M06.2']),
])

block('AC9M9A04', 9, 'Algebra', [
    ('Identify and graph a quadratic function',
     'Recognise a quadratic function and sketch its graph.',
     'y = x² − 4 is a parabola.',
     ['AC9M8A02.1', 'AC9M9A02.2']),
    ('Solve a quadratic equation graphically or numerically',
     'Solve a quadratic equation by reading a graph or testing values.',
     'x² − 4 = 0 when x = −2 or x = 2.',
     ['AC9M9A04.1']),
    ('Solve a monic quadratic algebraically',
     'Solve a monic quadratic equation with integer roots by factorising.',
     'x² + 5x + 6 = 0 gives (x + 2)(x + 3) = 0, so x = −2 or x = −3.',
     ['AC9M9A04.2', 'AC9M9A02.3']),
])

block('AC9M9A05', 9, 'Algebra', [
    ('Choose a linear or quadratic model',
     'Choose a linear or quadratic function to model an applied change.',
     'Constant speed suggests a linear model; area growing with side length suggests a quadratic model.',
     ['AC9M8A03.3', 'AC9M9A04.1']),
    ('Solve the chosen model',
     'Formulate and solve the linear or quadratic model.',
     'If h = −5t² + 20t, find h when t = 2.',
     ['AC9M9A05.1', 'AC9M9A04.3']),
    ('Evaluate the model and report findings',
     'Interpret the solution, evaluate the model and report the method.',
     'The model predicts a height of 20 m after 2 seconds, ignoring air resistance.',
     ['AC9M9A05.2']),
])

block('AC9M9A06', 9, 'Algebra', [
    ('Vary a parameter and observe the graph',
     'Use a digital tool to change a parameter and observe the graph of a function.',
     'Change a in y = ax² and watch the parabola become narrower.',
     ['AC9M8A04.1', 'AC9M9A04.1']),
    ('Connect graphical and algebraic changes',
     'Connect a change in an algebraic parameter with a change in the graph.',
     'Increasing the constant term moves a line or parabola up.',
     ['AC9M9A06.1']),
    ('Generalise a pattern from parameter experiments',
     'Generalise a pattern found by varying parameters.',
     'The graph of y = (x − h)² is the graph of y = x² shifted h units right.',
     ['AC9M9A06.2']),
])

block('AC9M9M01', 9, 'Measurement', [
    ('Calculate the volume of a cylinder',
     'Use V = πr²h to find the volume of a cylinder.',
     'A cylinder with radius 3 cm and height 10 cm has volume about 283 cm³.',
     ['AC9M8M03.2', 'AC9M8M02.1']),
    ('Calculate the surface area of a prism or cylinder',
     'Find the surface area of a right prism or cylinder.',
     'A cylinder’s surface area is 2πr² + 2πrh.',
     ['AC9M9M01.1', 'AC9M8M01.2']),
    ('Solve a practical volume or surface-area problem',
     'Solve a practical problem involving volume or surface area of a prism or cylinder.',
     'Find how much paint is needed for the outside of a cylindrical tank.',
     ['AC9M9M01.2']),
])

block('AC9M9M02', 9, 'Measurement', [
    ('Write a very large or small number in scientific notation',
     'Write a large or small measurement in scientific notation.',
     '3 400 000 = 3.4 × 10⁶.',
     ['AC9M7N03.2', 'AC9M9A01.1']),
    ('Calculate with measurements in scientific notation',
     'Calculate with very large or very small measurements written in scientific notation.',
     '(2 × 10⁵) × (3 × 10⁴) = 6 × 10⁹.',
     ['AC9M9M02.1']),
    ('Interpret a scientific-notation result in context',
     'Interpret a scientific-notation measurement or time scale in context.',
     'A bacterium 2 × 10⁻⁶ m long is 0.000002 m long.',
     ['AC9M9M02.2']),
])

block('AC9M9M03', 9, 'Measurement', [
    ('Solve a spatial problem with angle properties or similarity',
     'Solve a spatial problem using angle properties, scale or similar figures.',
     'Similar triangles with scale factor 2 have corresponding sides in the ratio 1 : 2.',
     ['AC9M8SP01.2', 'AC9M7M04.3']),
    ('Solve a spatial problem with Pythagoras',
     'Use Pythagoras’ theorem in a spatial problem.',
     'Find the diagonal of a 6 m by 8 m rectangle: 10 m.',
     ['AC9M8M06.3', 'AC9M9M03.1']),
    ('Solve a spatial problem with right-triangle trigonometry',
     'Use sine, cosine or tangent in a right-angled triangle problem.',
     'If the opposite side is 5 and the hypotenuse is 10, sin θ = 0.5.',
     ['AC9M9M03.2', 'AC9M9SP01.2']),
])

block('AC9M9M04', 9, 'Measurement', [
    ('Recognise that measurements are estimates',
     'Recognise that every measurement has some error or uncertainty.',
     'A length recorded as 12.0 cm is still an estimate.',
     ['AC9M7N05.2']),
    ('Calculate absolute and relative error',
     'Calculate absolute error and relative error of a measurement.',
     'If the true length is 50 cm and the measure is 49 cm, the absolute error is 1 cm and the relative error is 0.02.',
     ['AC9M9M04.1']),
    ('Calculate and interpret percentage error',
     'Calculate percentage error and interpret it in context.',
     'A relative error of 0.02 is a 2% error.',
     ['AC9M9M04.2', 'AC9M6N07.2']),
])

block('AC9M9M05', 9, 'Measurement', [
    ('Formulate a proportion, rate, ratio or scale problem',
     'Formulate a practical or financial problem involving direct proportion, rate, ratio or scale.',
     'A map scale is 1 : 50 000.',
     ['AC9M8M07.2', 'AC9M8M05.3']),
    ('Solve the proportion or scale model',
     'Solve the formulated problem.',
     'On a 1 : 50 000 map, 4 cm represents 2 km.',
     ['AC9M9M05.1']),
    ('Evaluate the model and report findings',
     'Interpret the solution, evaluate the model and report the method.',
     'The map distance represents 2 km if the scale is accurate.',
     ['AC9M9M05.2']),
])

block('AC9M9N01', 9, 'Number', [
    ('Distinguish rational and irrational numbers',
     'Decide whether a real number is rational or irrational.',
     '3/5 is rational; √5 is irrational.',
     ['AC9M8N01.3', 'AC9M7N04.1']),
    ('Place real numbers on a number line',
     'Locate rational and irrational numbers on a real number line.',
     '√2 lies between 1.4 and 1.5.',
     ['AC9M9N01.1', 'AC9M7N04.2']),
    ('Solve a problem involving real numbers',
     'Solve a problem that uses real numbers, with a digital tool if needed.',
     'A square with area 10 cm² has side length √10 cm, about 3.16 cm.',
     ['AC9M9N01.2', 'AC9M8N01.3']),
])

block('AC9M9P01', 9, 'Probability', [
    ('List compound outcomes with replacement',
     'List outcomes of a compound event when the first result is replaced.',
     'Drawing a marble, replacing it, then drawing again.',
     ['AC9M8P02.2']),
    ('List compound outcomes without replacement',
     'List outcomes of a compound event when the first result is not replaced.',
     'Drawing two cards without replacement changes the second draw.',
     ['AC9M9P01.1', 'AC9M4P01.3']),
    ('Assign probabilities to compound outcomes',
     'Assign probabilities to compound outcomes, including without replacement.',
     'If 3 of 5 marbles are red, P(first red) = 3/5 and then P(second red) = 2/4.',
     ['AC9M9P01.2', 'AC9M8P02.4']),
])

block('AC9M9P02', 9, 'Probability', [
    ('Estimate a probability from relative frequency',
     'Calculate a relative frequency and use it to estimate a probability.',
     'If an event happened 18 times in 50 trials, the estimated probability is 0.36.',
     ['AC9M7P02.2']),
    ('Find probabilities of and / or events from data',
     'Use data to estimate probabilities of “and”, inclusive “or” and exclusive “or” events.',
     'From a survey, estimate P(plays sport or music).',
     ['AC9M9P02.1', 'AC9M8P02.3']),
    ('Distinguish inclusive and exclusive or',
     'Distinguish inclusive “or” from exclusive “or” when estimating probabilities.',
     'Inclusive or includes students who do both; exclusive or does not.',
     ['AC9M9P02.2']),
])

block('AC9M9P03', 9, 'Probability', [
    ('Design a simulation for simple and compound events',
     'Design a repeated experiment or simulation that compares a simple event with a related compound event.',
     'Simulate one coin toss and two coin tosses.',
     ['AC9M8P03.1', 'AC9M9P01.3']),
    ('Compare simple and compound probabilities from simulation',
     'Compare simulated probabilities of a simple event and a related compound event.',
     'P(heads) is about 0.5; P(two heads) is about 0.25.',
     ['AC9M9P03.1']),
    ('Describe the results of the comparison',
     'Describe what the simulation shows about the simple and compound events.',
     'The compound event of two heads is less likely than a single heads.',
     ['AC9M9P03.2']),
])

block('AC9M9SP01', 9, 'Space', [
    ('Identify corresponding sides in similar right triangles',
     'Identify opposite, adjacent and hypotenuse sides for a given acute angle.',
     'For angle θ, the opposite side is across from θ.',
     ['AC9M8SP01.2', 'AC9M8M06.1', 'PML.MATH.BRIDGE.right-triangle-sides']),
    ('Recognise that sine, cosine and tangent stay constant for a given angle',
     'Recognise that sin, cos and tan of a given angle are the same in similar right triangles.',
     'If two right triangles have a 30° angle, they have the same sine ratio.',
     ['AC9M9SP01.1']),
    ('Use similarity to justify a trigonometric ratio',
     'Use similarity to explain why a trigonometric ratio depends only on the angle.',
     'Enlarging a right triangle multiplies all sides by the same factor, so the ratio stays the same.',
     ['AC9M9SP01.2', 'AC9M8SP01.3']),
])

block('AC9M9SP02', 9, 'Space', [
    ('Enlarge a shape by a scale factor',
     'Enlarge a shape by a given scale factor from a centre of enlargement.',
     'Enlarge a triangle by scale factor 2.',
     ['AC9M8SP01.2', 'AC9M6SP03.1']),
    ('Identify what stays the same under enlargement',
     'Identify that angles and shape stay the same under enlargement, while lengths change.',
     'An enlarged triangle has the same angles and longer sides.',
     ['AC9M9SP02.1']),
    ('Identify what changes under enlargement',
     'Identify that side lengths and area change under enlargement.',
     'A scale factor of 2 multiplies lengths by 2 and area by 4.',
     ['AC9M9SP02.2', 'AC9M8M01.2']),
])

block('AC9M9SP03', 9, 'Space', [
    ('Follow an algorithm based on a geometric construction',
     'Follow steps that use a geometric construction or theorem.',
     'Follow steps to construct a perpendicular bisector.',
     ['AC9M8SP04.2', 'AC9M8SP02.3']),
    ('Test and refine a geometric algorithm',
     'Test a geometric algorithm and refine a step that does not work.',
     'If a construction fails for an obtuse triangle, add a case for that situation.',
     ['AC9M9SP03.1']),
    ('Evaluate a refined geometric algorithm',
     'Discuss whether the refined algorithm works and why.',
     'The refined steps now work for acute, right and obtuse triangles.',
     ['AC9M9SP03.2']),
])

block('AC9M9ST01', 9, 'Statistics', [
    ('Identify how survey data were collected',
     'Find information in a survey report about how the data were obtained.',
     'The report says 400 adults were surveyed by phone.',
     ['AC9M8ST01.2', 'AC9M6ST02.2']),
    ('Interpret a reported sample mean or median',
     'Interpret a mean or median that a survey uses to estimate a population value.',
     'The sample mean weekly spend is $42.',
     ['AC9M9ST01.1', 'AC9M7ST01.3']),
    ('Comment on the quality of a survey estimate',
     'Comment on whether the sample and method support the reported estimate.',
     'A phone survey of volunteers may not represent all adults.',
     ['AC9M9ST01.2', 'AC9M8ST04.3']),
])

block('AC9M9ST02', 9, 'Statistics', [
    ('Compare sampling methods',
     'Compare how different sampling methods can change survey results.',
     'A convenience sample of shoppers may differ from a random sample of residents.',
     ['AC9M8ST02.1']),
    ('Identify how a representation can support a point of view',
     'Identify how a graph or summary can be chosen to support a particular view.',
     'A graph that starts at 90 can exaggerate a small change.',
     ['AC9M9ST02.1', 'AC9M6ST02.3']),
    ('Critique a survey’s method and representation',
     'Critique both the sampling method and the chosen representation.',
     'The sample is biased and the graph scale hides the true size of the change.',
     ['AC9M9ST02.2']),
])

block('AC9M9ST03', 9, 'Statistics', [
    ('Represent multiple numerical data sets',
     'Represent two or more numerical data sets with comparative displays.',
     'Use parallel boxplots or back-to-back stem plots.',
     ['AC9M7ST02.3']),
    ('Compare centre, spread and shape',
     'Compare distributions using centre, spread and shape.',
     'Group A has a higher median and a smaller spread than Group B.',
     ['AC9M9ST03.1', 'AC9M7ST01.1']),
    ('Describe the effect of outliers',
     'Describe how outliers affect measures of centre and spread.',
     'One very large value increases the mean and the range.',
     ['AC9M9ST03.2']),
])

block('AC9M9ST04', 9, 'Statistics', [
    ('Choose a display for a given data type',
     'Choose a suitable display for categorical, discrete or continuous data.',
     'Use a histogram for continuous numerical data.',
     ['AC9M7ST02.1', 'AC9M6ST01.3']),
    ('Justify the chosen display',
     'Justify why the chosen display suits the data and the question.',
     'A scatterplot is suitable because both variables are numerical.',
     ['AC9M9ST04.1']),
    ('Interpret the chosen display in context',
     'Interpret the display and relate it to the context.',
     'The histogram shows most journey times between 10 and 20 minutes.',
     ['AC9M9ST04.2']),
])

block('AC9M9ST05', 9, 'Statistics', [
    ('Plan an investigation with different kinds of data',
     'Plan an investigation that collects more than one kind of data.',
     'Collect both travel method and travel time.',
     ['AC9M8ST04.1', 'AC9M9ST04.1']),
    ('Analyse the data and report findings',
     'Analyse the collected data and report the findings.',
     'Students who walk have a lower median travel time than students who catch a bus.',
     ['AC9M9ST05.1', 'AC9M9ST03.2']),
    ('Discuss the strength of evidence',
     'Discuss how strongly the evidence supports the conclusion.',
     'The sample is small, so the conclusion is tentative.',
     ['AC9M9ST05.2', 'AC9M8ST04.3']),
])

# ===================== YEAR 10 =====================

block('AC9M10A01', 10, 'Algebra', [
    ('Apply exponent laws to products, quotients and powers of variables',
     'Simplify algebraic expressions using exponent laws for products, quotients and powers.',
     '(2x³)² = 4x⁶; x⁵ / x² = x³.',
     ['AC9M9A01.2']),
    ('Expand, factorise and simplify algebraic expressions',
     'Expand, factorise and simplify expressions using the distributive property and exponent laws.',
     'x(x + 3) − 2x = x² + x.',
     ['AC9M10A01.1', 'AC9M9A02.2']),
    ('Solve an equation that uses exponent laws',
     'Solve an equation after simplifying with exponent laws and the distributive property.',
     '2(x³ × x) = 16, so 2x⁴ = 16 and x⁴ = 8.',
     ['AC9M10A01.2', 'AC9M8A02.2']),
])

block('AC9M10A02', 10, 'Algebra', [
    ('Solve a linear inequality in two related quantities',
     'Solve a linear inequality and interpret the solution set.',
     '3x − 5 ≤ 10, so x ≤ 5.',
     ['AC9M8A02.3', 'AC9M8N04.2']),
    ('Solve simultaneous linear equations algebraically',
     'Solve a pair of simultaneous linear equations by substitution or elimination.',
     'x + y = 7 and x − y = 1 give x = 4, y = 3.',
     ['AC9M8A02.2', 'AC9M8A01.2', 'AC9M8N04.2', 'AC9M7N06.1', 'AC9M6N05.1', 'AC9M6SP02.1', 'AC9M9A03.1']),
    ('Interpret simultaneous equations graphically',
     'Interpret the solution of simultaneous equations as the intersection of two lines.',
     'The lines y = x + 1 and y = −x + 7 meet at (3, 4).',
     ['AC9M10A02.2', 'AC9M9A03.1', 'AC9M6SP02.1', 'AC9M8A02.1']),
    ('Communicate a simultaneous-equation solution in context',
     'Explain what the algebraic or graphical solution means in a real situation.',
     'The two plans cost the same at 4 hours: both cost $28.',
     ['AC9M10A02.3', 'AC9M8A03.3']),
])

block('AC9M10A03', 10, 'Algebra', [
    ('Recognise an exponential relation from a table or rule',
     'Recognise an exponential relation from a rule, table or description of repeated multiplication.',
     'y = 3 × 2^x grows by multiplying by 2 each time x increases by 1.',
     ['AC9M9A01.3', 'AC9M8A02.1']),
    ('Connect algebraic and graphical forms of an exponential relation',
     'Match an exponential rule with its graph.',
     'The graph of y = 2^x rises slowly at first, then more steeply.',
     ['AC9M10A03.1']),
    ('Solve a related exponential equation',
     'Solve a simple exponential equation, using a digital tool if needed.',
     '2^x = 16, so x = 4.',
     ['AC9M10A03.2', 'AC9M9A01.3']),
])

block('AC9M10A04', 10, 'Algebra', [
    ('Choose a linear, quadratic or exponential growth or decay model',
     'Choose a suitable model for a growth or decay situation, including finance.',
     'Compound interest suggests an exponential model.',
     ['AC9M9A05.1', 'AC9M10A03.1']),
    ('Formulate and solve the chosen model',
     'Write and solve the chosen linear, quadratic or exponential model.',
     'A balance of $1000 growing by 5% each year is 1000 × 1.05^n.',
     ['AC9M10A04.1', 'AC9M10A03.3']),
    ('Evaluate and modify the model',
     'Interpret the solution, evaluate assumptions and modify the model if needed.',
     'The model assumes the interest rate stays the same each year.',
     ['AC9M10A04.2', 'AC9M9A05.3']),
])

block('AC9M10A05', 10, 'Algebra', [
    ('Explore a function or relation with a digital tool',
     'Use a digital tool to explore a function or relation by changing inputs or parameters.',
     'Explore how the graph of y = a × 2^x changes when a changes.',
     ['AC9M9A06.1', 'AC9M10A03.2']),
    ('Make and test a conjecture about a function',
     'Make a conjecture about a function or relation and test it.',
     'I think y = 2^x is always positive. Test several x-values.',
     ['AC9M10A05.1']),
    ('Generalise a pattern from function experiments',
     'Generalise a pattern found while experimenting with functions and relations.',
     'If a function is multiplied by −1, its graph is reflected in the x-axis.',
     ['AC9M10A05.2']),
])

block('AC9M10M01', 10, 'Measurement', [
    ('Find the surface area of a composite object',
     'Find the surface area of a composite object by adding the exposed faces.',
     'A cube on top of a larger cube: add the exposed faces.',
     ['AC9M9M01.2']),
    ('Find the volume of a composite object',
     'Find the volume of a composite object by adding or subtracting volumes of simpler solids.',
     'A solid made from a rectangular prism and a triangular prism: add the two volumes.',
     ['AC9M10M01.1', 'AC9M9M01.1']),
    ('Solve a practical composite measurement problem',
     'Solve a practical problem involving surface area or volume of a composite object.',
     'Find the volume of a shed made from a rectangular prism and a triangular prism roof space.',
     ['AC9M10M01.2']),
])

block('AC9M10M02', 10, 'Measurement', [
    ('Read a value on a logarithmic scale',
     'Read a quantity from a logarithmic scale.',
     'On a Richter-style scale, each step of 1 represents a tenfold change.',
     ['AC9M9M02.1', 'AC9M9A01.1']),
    ('Compare quantities using a logarithmic scale',
     'Compare two quantities shown on a logarithmic scale.',
     'A value of 5 is ten times a value of 4 on a base-10 log scale.',
     ['AC9M10M02.1']),
    ('Interpret change on a logarithmic scale',
     'Interpret a change in a logarithmic-scale context involving small or large quantities.',
     'An increase of 2 on a base-10 log scale means the quantity became 100 times as large.',
     ['AC9M10M02.2']),
])

block('AC9M10M03', 10, 'Measurement', [
    ('Apply Pythagoras in a practical right-triangle problem',
     'Use Pythagoras’ theorem to find a missing length in a practical situation.',
     'A 13 m guy wire from the top of a 12 m pole meets the ground 5 m from the base.',
     ['AC9M8M06.3', 'AC9M7N01.3', 'AC9M8A02.2']),
    ('Use sine, cosine or tangent to find a side',
     'Use a trigonometric ratio to find a missing side in a right-angled triangle.',
     'If the adjacent side is 8 m and the angle is 30°, the opposite side is 8 tan 30°.',
     ['AC9M9SP01.2', 'AC9M7N08.2', 'AC9M7N06.4']),
    ('Use inverse trigonometry to find an angle',
     'Use inverse sine, cosine or tangent to find an unknown angle.',
     'If tan θ = 3/4, then θ ≈ 37°.',
     ['AC9M10M03.2']),
    ('Solve an elevation, depression or direction problem',
     'Solve a practical problem involving an angle of elevation, depression or a direction.',
     'From 20 m away, the angle of elevation to a roof is 35°. Find the roof height.',
     ['AC9M10M03.1', 'AC9M10M03.3', 'AC9M9M03.3']),
])

block('AC9M10M04', 10, 'Measurement', [
    ('Identify sources of measurement error',
     'Identify likely sources of error in a practical measurement.',
     'A tape that is not pulled tight can make a length too long.',
     ['AC9M9M04.1']),
    ('Trace how a measurement error affects a result',
     'Trace how an error in a measurement affects a calculated result.',
     'If a radius is measured 0.1 cm too large, the calculated circle area is too large.',
     ['AC9M10M04.1', 'AC9M9M04.3']),
    ('Interpret the impact of error on accuracy',
     'Interpret whether a result is accurate enough for the practical purpose.',
     'A 2% error may be acceptable for a garden bed but not for a machine part.',
     ['AC9M10M04.2']),
])

block('AC9M10M05', 10, 'Measurement', [
    ('Formulate a proportion or scaling problem',
     'Formulate a practical problem involving proportion or scaling of objects.',
     'A model car is built at scale 1 : 18.',
     ['AC9M9M05.2', 'AC9M9SP02.3']),
    ('Solve the scaling model',
     'Solve the proportion or scaling problem.',
     'If the real car is 4.5 m long, the model is 25 cm long.',
     ['AC9M10M05.1']),
    ('Evaluate and modify the scaling model',
     'Interpret the solution, evaluate assumptions and modify the model if needed.',
     'The scale model assumes every length is scaled equally; some details may not be.',
     ['AC9M10M05.2', 'AC9M9M05.3']),
])

block('AC9M10N01', 10, 'Number', [
    ('Compare exact and approximate real-number values',
     'Compare an exact real-number value with an approximation.',
     '√2 is exact; 1.41 is an approximation.',
     ['AC9M9N01.3']),
    ('Calculate with approximations in repeated steps',
     'Carry out a repeated calculation using rounded values and observe the accumulated effect.',
     'Rounding 1/3 to 0.33 and adding it three times gives 0.99, not 1.',
     ['AC9M10N01.1', 'AC9M8N03.2']),
    ('Compare results from exact and approximate methods',
     'Compare the result of an exact calculation with the result from approximations.',
     'Using π = 3.14 gives a slightly different circumference from using a more precise value of π.',
     ['AC9M10N01.2', 'AC9M8N01.3']),
])

block('AC9M10P01', 10, 'Probability', [
    ('Interpret conditional language',
     'Interpret phrases such as “if … then”, “given”, “of” and “knowing that” in a probability situation.',
     '“The probability of rain given that it is cloudy” is a conditional probability.',
     ['AC9M9P01.3', 'AC9M8P01.2', 'PML.MATH.BRIDGE.conditional-language']),
    ('Restrict a sample space using given information',
     'Restrict the sample space to the outcomes that satisfy the given condition.',
     'If a dice shows an even number, the remaining outcomes are 2, 4 and 6.',
     ['AC9M10P01.1', 'AC9M7P01.1']),
    ('Calculate a conditional probability from a two-way table',
     'Calculate a conditional probability from a two-way table.',
     'Of 12 students who play sport, 3 also play music, so P(music | sport) = 3/12.',
     ['AC9M10P01.2', 'AC9M8P02.4', 'AC9M10ST04.2', 'AC9M6N07.1', 'AC9M5N04.3']),
    ('Calculate a conditional probability from a tree or fraction',
     'Calculate a conditional probability using a tree diagram or a fraction of a restricted group.',
     'Given that the first card is an ace, the chance the second is an ace is 3/51.',
     ['AC9M10P01.3', 'AC9M9P01.2']),
])

block('AC9M10P02', 10, 'Probability', [
    ('Design a simulation of a conditional probability',
     'Design a repeated experiment or digital simulation that models a conditional situation.',
     'Simulate drawing two cards and keep only the trials where the first card is red.',
     ['AC9M9P03.1', 'AC9M10P01.2']),
    ('Estimate a conditional probability from simulation',
     'Use simulation results to estimate a conditional probability.',
     'In 80 trials where the first card was red, 30 second cards were red, so the estimate is 30/80.',
     ['AC9M10P02.1', 'AC9M10P01.3']),
    ('Interpret simulation results for a conditional situation',
     'Interpret the simulation and compare it with a calculated conditional probability if available.',
     'The simulated 0.375 is close to the calculated 3/8.',
     ['AC9M10P02.2']),
])

block('AC9M10SP01', 10, 'Space', [
    ('Write a short deductive argument about a plane shape',
     'Use given facts and a theorem to write a short proof about a plane shape.',
     'Prove that the base angles of an isosceles triangle are equal.',
     ['AC9M8SP02.3', 'AC9M7M05.3']),
    ('Apply a theorem to solve a spatial problem',
     'Use a known theorem to find an unknown length or angle.',
     'Use the angle sum of a triangle and vertically opposite angles to find an unknown angle.',
     ['AC9M10SP01.1', 'AC9M7M04.3']),
    ('Check that each proof step is justified',
     'Check that every step in a spatial argument follows from a given fact or theorem.',
     'Each line of the proof names the reason, such as “alternate angles are equal”.',
     ['AC9M10SP01.2']),
])

block('AC9M10SP02', 10, 'Space', [
    ('Read a network diagram',
     'Interpret a network diagram that represents relationships or connections.',
     'Towns are vertices and roads are edges.',
     ['AC9M7SP01.2']),
    ('Describe connectedness of a network',
     'Describe whether a network is connected and identify isolated parts.',
     'If every town can be reached from every other town, the network is connected.',
     ['AC9M10SP02.1']),
    ('Use a network to answer a practical question',
     'Use a network to answer a practical question about connections.',
     'Is there a path from the station to the library using only the marked walkways?',
     ['AC9M10SP02.2']),
])

block('AC9M10SP03', 10, 'Space', [
    ('Design an algorithm for a spatial problem',
     'Design an algorithm that uses steps, decisions and digital tools to solve a spatial problem.',
     'Design steps to find the shortest path on a simple network.',
     ['AC9M9SP03.2', 'AC9M10SP02.3']),
    ('Test and refine the spatial algorithm',
     'Test the algorithm and refine it when a case fails.',
     'If two paths have the same length, add a rule for choosing one.',
     ['AC9M10SP03.1']),
    ('Communicate and justify the spatial solution',
     'Communicate the solution and justify why the algorithm works.',
     'The algorithm checks every edge from the current vertex and keeps the shortest known path.',
     ['AC9M10SP03.2']),
])

block('AC9M10ST01', 10, 'Statistics', [
    ('Identify a statistical claim in a media report',
     'Identify a claim, inference or conclusion in a statistical media report.',
     'A report claims that a new program raised average test scores.',
     ['AC9M9ST01.3', 'AC9M9ST02.3']),
    ('Identify bias and ethical issues in a report',
     'Identify possible sources of bias and ethical concerns in a statistical report.',
     'The survey asked only people who already used the product.',
     ['AC9M10ST01.1']),
    ('Evaluate whether the evidence supports the claim',
     'Decide whether the data, method and ethics support the reported claim.',
     'The sample is biased, so the claim is not well supported.',
     ['AC9M10ST01.2']),
])

block('AC9M10ST02', 10, 'Statistics', [
    ('Construct or read a boxplot',
     'Construct or read a boxplot for a continuous numerical variable.',
     'A boxplot shows the median, quartiles and any outliers.',
     ['AC9M9ST03.2', 'AC9M7ST01.1']),
    ('Compare distributions using boxplots',
     'Compare two continuous distributions using boxplots.',
     'Class A has a higher median and a smaller interquartile range than Class B.',
     ['AC9M10ST02.1']),
    ('Describe centre, spread, shape and outliers',
     'Describe a continuous distribution in terms of centre, spread, shape and outliers.',
     'The distribution is skewed right, with one high outlier.',
     ['AC9M10ST02.2', 'AC9M9ST03.3']),
])

block('AC9M10ST03', 10, 'Statistics', [
    ('Construct a scatterplot',
     'Construct a scatterplot for two numerical variables.',
     'Plot hours studied against test score.',
     ['AC9M9ST04.2', 'AC9M6SP02.1']),
    ('Describe association by direction and strength',
     'Describe the association between two variables as positive or negative, and as weak or strong.',
     'The scatterplot shows a strong positive association.',
     ['AC9M10ST03.1']),
    ('Comment on linearity of an association',
     'Comment on whether the association looks linear.',
     'The points lie close to a straight line, so a linear model may be reasonable.',
     ['AC9M10ST03.2', 'AC9M8A02.1']),
])

block('AC9M10ST04', 10, 'Statistics', [
    ('Construct a two-way table',
     'Construct a two-way table for two categorical variables.',
     'A table of year level by preferred sport.',
     ['AC9M8P02.1', 'AC9M6ST01.1']),
    ('Read joint and marginal counts from a two-way table',
     'Read cell counts, row totals and column totals from a two-way table.',
     '18 of 40 Year 10 students chose soccer.',
     ['AC9M10ST04.1']),
    ('Discuss a possible relationship between categorical variables',
     'Use a two-way table to discuss whether two categorical variables appear related.',
     'A higher proportion of Year 10 than Year 7 students chose soccer.',
     ['AC9M10ST04.2']),
])

block('AC9M10ST05', 10, 'Statistics', [
    ('Plan a bivariate investigation',
     'Plan an investigation that collects bivariate data.',
     'Collect height and arm span for a sample of students.',
     ['AC9M9ST05.1', 'AC9M10ST03.1']),
    ('Analyse bivariate data and report findings',
     'Analyse the bivariate data with a scatterplot or two-way table and report findings.',
     'The scatterplot shows a positive association between height and arm span.',
     ['AC9M10ST05.1', 'AC9M10ST03.3', 'AC9M10ST04.3']),
    ('Evaluate limitations of bivariate inferences',
     'Evaluate the findings and discuss limitations of any inference.',
     'Association does not prove that one variable causes the other, and the sample may be limited.',
     ['AC9M10ST05.2']),
])
