"""Foundation to Year 10 Physics and Chemistry skills, authored bottom-up.

Physical sciences become Physics. Chemical sciences become Chemistry.
Each official ACARA V9 description splits into 3–5 atomic English skills.
"""
from stem_skill_lib import block

# --- Physics: Foundation ---
block('AC9SFU02', 0, 'Physics', 'Physical sciences', [
    ('Notice that objects can move',
     'Observe that an object can change place, roll, slide, swing or stay still.',
     'A toy car rolls across the floor when it is given a gentle push.',
     []),
    ('Describe how size and shape affect movement',
     'Compare how large, small, round or flat objects move on the same surface.',
     'A round ball rolls farther than a flat block on the same ramp.',
     ['AC9SFU02.1']),
    ('Describe how material affects movement',
     'Notice that objects made of different materials can slide or roll differently.',
     'A rubber eraser stops sooner than a smooth plastic lid on the same table.',
     ['AC9SFU02.1']),
    ('Predict a simple change in movement',
     'Say whether an object is likely to start, stop or change direction after a push or a slope.',
     'A ball on a ramp will start moving down the slope.',
     ['AC9SFU02.2', 'AC9SFU02.3']),
])

# --- Chemistry: Foundation ---
block('AC9SFU03', 0, 'Chemistry', 'Chemical sciences', [
    ('Recognise that objects are made of materials',
     'Name the material an everyday object is made from, such as wood, metal, plastic or fabric.',
     'A spoon may be made of metal and a cup may be made of plastic.',
     []),
    ('Describe observable properties of materials',
     'Describe colour, hardness, shine, texture or whether a material bends.',
     'A metal spoon is hard and shiny. A woollen scarf is soft.',
     ['AC9SFU03.1']),
    ('Sort objects by material properties',
     'Group objects by a shared property such as flexible, hard or see-through.',
     'Glass and clear plastic can be grouped as see-through materials.',
     ['AC9SFU03.2']),
    ('Match a material to a simple use',
     'Choose a material for a simple job because of one of its properties.',
     'A raincoat is made of a material that does not soak up water.',
     ['AC9SFU03.2', 'AC9SFU03.3']),
])

# --- Physics: Year 1 ---
block('AC9S1U03', 1, 'Physics', 'Physical sciences', [
    ('Identify a push and a pull',
     'Recognise a push as a force that moves something away and a pull as a force that moves something closer.',
     'Opening a drawer is a pull. Closing it is a push.',
     ['AC9SFU02.1']),
    ('Describe force strength',
     'Compare a gentle force with a strong force and say which one changes motion more.',
     'A strong push sends a trolley farther than a gentle push.',
     ['AC9S1U03.1']),
    ('Describe force direction',
     'Say which way a push or pull acts and how that direction changes motion.',
     'Pushing a ball to the left makes it roll left.',
     ['AC9S1U03.1']),
    ('Predict how a force changes motion or shape',
     'Predict whether a force will start, stop, speed up or squash an object.',
     'Squeezing a sponge changes its shape. Pushing a toy car changes its motion.',
     ['AC9S1U03.2', 'AC9S1U03.3']),
])

# --- Physics: Year 2 ---
block('AC9S2U02', 2, 'Physics', 'Physical sciences', [
    ('Make a sound by an action',
     'Produce a sound by plucking, tapping, blowing or shaking an object.',
     'Plucking a rubber band makes a sound.',
     ['AC9S1U03.1']),
    ('Make a variety of sounds',
     'Change the loudness or pitch of a sound by changing the action or the object.',
     'A tighter rubber band makes a higher sound than a loose one.',
     ['AC9S2U02.1']),
    ('Recognise that sound makes objects vibrate',
     'Notice that a sounding object shakes or vibrates.',
     'Rice grains jump on a drum skin while the drum is sounding.',
     ['AC9S2U02.1']),
    ('Link a sound source to vibration',
     'Explain that the vibrating object is the source of the sound.',
     'A guitar string vibrates and that vibration is heard as sound.',
     ['AC9S2U02.3']),
])

# --- Chemistry: Year 2 ---
block('AC9S2U03', 2, 'Chemistry', 'Chemical sciences', [
    ('Recognise a physical change',
     'Identify a change that alters shape or size without making a new material.',
     'Folding paper changes its shape. The paper is still paper.',
     ['AC9SFU03.2']),
    ('Bend, twist or stretch a material',
     'Explore how bending, twisting or stretching changes an object’s shape.',
     'A plastic ruler bends and then returns towards its original shape.',
     ['AC9S2U03.1']),
    ('Break a material into smaller pieces',
     'Observe that breaking an object into pieces does not change what the material is.',
     'A broken chalk stick is still chalk.',
     ['AC9S2U03.1']),
    ('Compare actions that change materials physically',
     'Describe which actions change shape and which leave the material the same.',
     'Stretching a rubber band changes its shape. The band is still rubber.',
     ['AC9S2U03.2', 'AC9S2U03.3']),
])

# --- Physics: Year 3 ---
block('AC9S3U03', 3, 'Physics', 'Physical sciences', [
    ('Identify sources of heat energy',
     'Name everyday sources of heat such as the Sun, a flame, friction or an electric heater.',
     'Sunlight warms a dark bench. Rubbing hands together warms them.',
     ['AC9S2U02.3']),
    ('Describe heat moving from warmer to cooler',
     'Explain that heat energy moves from a warmer object to a cooler object.',
     'A warm spoon cools in a cup of cold water.',
     ['AC9S3U03.1']),
    ('Observe a temperature change',
     'Notice that an object becomes warmer or cooler when heat is transferred.',
     'Cold milk warms after it sits in a warm room.',
     ['AC9S3U03.2']),
    ('Compare heat transfer between objects',
     'Compare how quickly different objects warm or cool when heat moves.',
     'A metal spoon in hot soup becomes hot faster than a wooden spoon.',
     ['AC9S3U03.3']),
])

# --- Chemistry: Year 3 ---
block('AC9S3U04', 3, 'Chemistry', 'Chemical sciences', [
    ('Describe properties of solids',
     'Describe a solid as having a fixed shape and taking up a fixed amount of space.',
     'An ice cube keeps its shape until it melts.',
     ['AC9S2U03.1']),
    ('Describe properties of liquids',
     'Describe a liquid as taking the shape of its container while keeping its amount.',
     'Water poured into a jug takes the jug’s shape.',
     ['AC9S3U04.1']),
    ('Link heating to melting',
     'Observe that adding heat can change a solid into a liquid.',
     'Ice melts into water when it is warmed.',
     ['AC9S3U04.1', 'AC9S3U03.2']),
    ('Link cooling to freezing',
     'Observe that removing heat can change a liquid into a solid.',
     'Water freezes into ice in a freezer.',
     ['AC9S3U04.2', 'AC9S3U04.3']),
])

# --- Physics: Year 4 ---
block('AC9S4U03', 4, 'Physics', 'Physical sciences', [
    ('Identify a force between two objects',
     'Recognise that a force is exerted when one object acts on another.',
     'A magnet pulls a paperclip. The magnet and the paperclip interact.',
     ['AC9S1U03.4']),
    ('Investigate friction',
     'Describe friction as a force that opposes sliding and can slow or stop motion.',
     'A shoe grips a rough path better than a smooth wet floor.',
     ['AC9S4U03.1']),
    ('Investigate gravity',
     'Describe gravity as a force that pulls objects towards Earth.',
     'A dropped ball falls down, not up.',
     ['AC9S4U03.1']),
    ('Investigate magnetic forces',
     'Describe how magnets attract or repel and how that force can change motion.',
     'Two north poles push apart. A magnet pulls a steel pin.',
     ['AC9S4U03.1']),
])

# --- Chemistry: Year 4 ---
block('AC9S4U04', 4, 'Chemistry', 'Chemical sciences', [
    ('Compare natural and made materials',
     'Distinguish materials found in nature from materials people manufacture.',
     'Wool is a natural fibre. Nylon is a made fibre.',
     ['AC9S3U04.1']),
    ('Describe properties of fibres, metals, glass and plastics',
     'Describe hardness, flexibility, transparency or conductivity for common material groups.',
     'Glass is hard and often transparent. Many plastics are light and flexible.',
     ['AC9S4U04.1']),
    ('Link a property to a use',
     'Explain why a material is chosen for a job because of one or more properties.',
     'Copper is used in wires because it conducts electricity.',
     ['AC9S4U04.2']),
    ('Choose a material for a purpose',
     'Select a suitable material for a simple design by comparing properties.',
     'A cooking pot is made of metal because metal can take heat.',
     ['AC9S4U04.3']),
])

# --- Physics: Year 5 ---
block('AC9S5U03', 5, 'Physics', 'Physical sciences', [
    ('Identify sources of light',
     'Name objects that give out light and objects that only reflect light.',
     'The Sun and a lamp give out light. The Moon reflects sunlight.',
     ['AC9S3U03.1']),
    ('Describe light travelling in a straight path',
     'Explain that light travels in straight lines from a source.',
     'A torch beam makes a straight bright path in dusty air.',
     ['AC9S5U03.1']),
    ('Explain how a shadow forms',
     'Explain a shadow as a region where an opaque object blocks light.',
     'A hand in a torch beam casts a dark shape on the wall.',
     ['AC9S5U03.2']),
    ('Describe reflection and refraction of light',
     'Describe light bouncing from a surface and light changing direction as it enters a new material.',
     'A mirror reflects a face. A straw looks bent in a glass of water.',
     ['AC9S5U03.2']),
])

# --- Chemistry: Year 5 ---
block('AC9S5U04', 5, 'Chemistry', 'Chemical sciences', [
    ('Model particles in a solid',
     'Describe solid particles as close together and vibrating in fixed places.',
     'Ice particles stay packed, so ice keeps its shape.',
     ['AC9S3U04.1']),
    ('Model particles in a liquid',
     'Describe liquid particles as close together but able to move past one another.',
     'Water particles can slide, so water takes the shape of a cup.',
     ['AC9S5U04.1']),
    ('Model particles in a gas',
     'Describe gas particles as far apart and moving freely.',
     'Air particles spread out to fill a balloon.',
     ['AC9S5U04.2']),
    ('Explain observable properties with particle motion',
     'Use particle arrangement and motion to explain why solids, liquids and gases behave differently.',
     'A gas can be compressed because its particles have space between them.',
     ['AC9S5U04.1', 'AC9S5U04.2', 'AC9S5U04.3']),
])

# --- Physics: Year 6 ---
block('AC9S6U03', 6, 'Physics', 'Physical sciences', [
    ('Identify parts of a simple circuit',
     'Name a cell, wires, switch and lamp or buzzer in a simple circuit.',
     'A closed loop with a cell and a lamp lets the lamp light.',
     ['AC9S4U03.1']),
    ('Describe conductors and insulators',
     'Distinguish materials that let electric current pass from materials that do not.',
     'Copper wire conducts. Plastic coating around the wire insulates.',
     ['AC9S6U03.1']),
    ('Trace energy transfer in a circuit',
     'Describe electrical energy from the cell being transferred to light, sound or heat.',
     'A lamp transfers electrical energy into light and heat.',
     ['AC9S6U03.1']),
    ('Predict whether a circuit will work',
     'Predict whether a lamp will light from the circuit path and the materials used.',
     'A gap in the wire, or a plastic break in the path, stops the lamp lighting.',
     ['AC9S6U03.2', 'AC9S6U03.3']),
])

# --- Chemistry: Year 6 ---
block('AC9S6U04', 6, 'Chemistry', 'Chemical sciences', [
    ('Recognise a reversible change',
     'Identify a change that can be undone, such as melting or dissolving.',
     'Salt dissolved in water can be recovered by evaporating the water.',
     ['AC9S5U04.4']),
    ('Describe dissolving as a reversible change',
     'Explain dissolving as a substance spreading through a liquid and able to be recovered.',
     'Sugar disappears in tea and can return as crystals if the water evaporates.',
     ['AC9S6U04.1']),
    ('Recognise an irreversible change',
     'Identify a change that produces a new substance, such as cooking or rusting.',
     'Toasting bread makes a new substance that cannot be turned back into fresh bread.',
     ['AC9S6U04.1']),
    ('Compare reversible and irreversible changes',
     'Decide whether a change can be reversed and whether a new substance has formed.',
     'Melting ice is reversible. Burning paper is irreversible.',
     ['AC9S6U04.2', 'AC9S6U04.3']),
])

# --- Physics: Year 7 ---
block('AC9S7U04', 7, 'Physics', 'Physical sciences', [
    ('Represent a force with size and direction',
     'Draw or describe a force by its strength and the direction it acts.',
     'A 5 N pull to the right can be shown as an arrow pointing right.',
     ['AC9S4U03.3', 'AC9M7N08.2']),
    ('Identify balanced forces',
     'Recognise balanced forces as forces that cancel, so motion does not change.',
     'A book resting on a table has gravity down and the table’s support up.',
     ['AC9S7U04.1']),
    ('Identify unbalanced forces',
     'Recognise unbalanced forces as a net force that changes motion.',
     'If the push on a trolley is greater than friction, the trolley speeds up.',
     ['AC9S7U04.2']),
    ('Relate motion change to mass and force',
     'Explain that a larger net force or a smaller mass produces a greater change in motion.',
     'The same push speeds up an empty cart more than a loaded cart.',
     ['AC9S7U04.3', 'AC9M7A03.1']),
])

# --- Chemistry: Year 7 ---
block('AC9S7U05', 7, 'Chemistry', 'Chemical sciences', [
    ('Describe particle arrangement in a substance',
     'Describe how closely particles are packed in a solid, liquid or gas.',
     'Solid particles are packed in a regular pattern.',
     ['AC9S5U04.4']),
    ('Describe particle motion',
     'Describe vibration in solids and freer motion in liquids and gases.',
     'Gas particles move quickly and collide with the walls of a container.',
     ['AC9S7U05.1']),
    ('Describe attraction between particles',
     'Explain that attractions between particles are strongest in solids and weakest in gases.',
     'Water stays as droplets because particles attract one another.',
     ['AC9S7U05.1']),
    ('Relate particle theory to properties',
     'Use arrangement, motion and attraction to explain shape, flow and compressibility.',
     'A liquid flows because particles can move past one another while still attracting.',
     ['AC9S7U05.2', 'AC9S7U05.3']),
])

block('AC9S7U06', 7, 'Chemistry', 'Chemical sciences', [
    ('Distinguish a pure substance from a mixture',
     'Identify a pure substance as one kind of particle and a mixture as more than one kind.',
     'Distilled water is pure. Salt water is a mixture.',
     ['AC9S7U05.4']),
    ('Describe properties used to separate mixtures',
     'Name properties such as particle size, magnetism, solubility or boiling point.',
     'Iron filings can be lifted from sand with a magnet.',
     ['AC9S7U06.1']),
    ('Choose a separation method',
     'Select filtration, evaporation, magnetic separation or similar from the mixture’s properties.',
     'Sand can be filtered from water because sand particles are too large to pass through the paper.',
     ['AC9S7U06.2']),
    ('Explain a separation using particle ideas',
     'Explain why a chosen method separates the mixture.',
     'Evaporation leaves salt behind because water particles escape as a gas.',
     ['AC9S7U06.3', 'AC9S6U04.2']),
])

# --- Physics: Year 8 ---
block('AC9S8U05', 8, 'Physics', 'Physical sciences', [
    ('Classify kinetic energy',
     'Identify kinetic energy as the energy of a moving object.',
     'A rolling ball has kinetic energy.',
     ['AC9S7U04.4']),
    ('Classify potential energy',
     'Identify stored energy, such as gravitational or elastic potential energy.',
     'A stretched spring and a raised book both store potential energy.',
     ['AC9S8U05.1']),
    ('Trace energy transfer in a simple system',
     'Follow energy as it moves from one object or store to another.',
     'A falling apple transfers gravitational potential energy into kinetic energy.',
     ['AC9S8U05.2']),
    ('Trace energy transformation in a simple system',
     'Describe energy changing form, such as electrical to light or chemical to kinetic.',
     'A torch transforms chemical energy in the cell into light and heat.',
     ['AC9S8U05.3', 'AC9S6U03.3']),
])

# --- Chemistry: Year 8 ---
block('AC9S8U06', 8, 'Chemistry', 'Chemical sciences', [
    ('Classify elements, compounds and mixtures',
     'Sort matter into elements, compounds or mixtures.',
     'Oxygen is an element. Water is a compound. Air is a mixture.',
     ['AC9S7U06.1']),
    ('Read symbols for elements',
     'Use element symbols such as H, O and Fe.',
     'The symbol for carbon is C.',
     ['AC9S8U06.1']),
    ('Read formulas for molecules and compounds',
     'Interpret a formula as the kinds and numbers of atoms in a substance.',
     'H2O means two hydrogen atoms and one oxygen atom.',
     ['AC9S8U06.2']),
    ('Compare models of elements and compounds',
     'Compare word, symbol, 2-D and 3-D representations of the same substance.',
     'A water molecule can be drawn as H–O–H or as a bent ball model.',
     ['AC9S8U06.3']),
])

block('AC9S8U07', 8, 'Chemistry', 'Chemical sciences', [
    ('Distinguish a physical change from a chemical change',
     'Decide whether a change keeps the same substances or makes new substances.',
     'Melting wax is physical. Burning wax is chemical.',
     ['AC9S6U04.4', 'AC9S8U06.1']),
    ('Identify signs of a chemical reaction',
     'Recognise signs such as a new solid, a gas, a colour change or a lasting temperature change.',
     'Fizzing when vinegar meets baking soda is a sign of a new gas.',
     ['AC9S8U07.1']),
    ('Identify energy change in a reaction',
     'Recognise a reaction that releases heat or takes heat in.',
     'A hand warmer becomes hot as the reaction releases energy.',
     ['AC9S8U07.2']),
    ('Explain a chemical change as rearrangement',
     'Describe a chemical change as atoms rearranging into new substances.',
     'Hydrogen and oxygen can rearrange to form water.',
     ['AC9S8U07.1', 'AC9S8U06.3']),
])

# --- Physics: Year 9 ---
block('AC9S9U04', 9, 'Physics', 'Physical sciences', [
    ('Describe energy transfer by waves',
     'Describe a wave as a disturbance that transfers energy through a medium or space.',
     'A ripple transfers energy across water.',
     ['AC9S8U05.3', 'AC9S2U02.4']),
    ('Describe energy transfer by particles',
     'Describe energy transfer by moving particles, such as conduction or radiation particles.',
     'Warm air rising is energy carried by moving particles.',
     ['AC9S9U04.1']),
    ('Choose a wave model for a phenomenon',
     'Use a wave model when the phenomenon shows spreading, reflection or interference.',
     'Echoes are explained well by a wave model of sound.',
     ['AC9S9U04.1']),
    ('Choose a particle model for a phenomenon',
     'Use a particle model when energy is carried by moving matter.',
     'Heat moving along a metal spoon is explained well by particle motion.',
     ['AC9S9U04.2', 'AC9S9U04.3']),
])

block('AC9S9U05', 9, 'Physics', 'Physical sciences', [
    ('State conservation of energy',
     'State that energy in a closed system is transferred or transformed, not created or destroyed.',
     'The energy a lamp uses becomes light and heat.',
     ['AC9S8U05.4']),
    ('Identify energy inputs and outputs',
     'Name the useful output and the wasted output of a simple system.',
     'A kettle’s useful output is heated water. Some energy is lost as heat to the air.',
     ['AC9S9U05.1']),
    ('Calculate a simple efficiency',
     'Find efficiency as useful energy output divided by energy input.',
     'If 40 J of 100 J becomes useful light, efficiency is 40%.',
     ['AC9S9U05.2', 'AC9M5N04.1', 'AC9M7N08.2']),
    ('Compare systems by efficiency',
     'Compare two systems by how much input energy becomes useful output.',
     'An LED lamp is more efficient than an old filament lamp for the same light.',
     ['AC9S9U05.3']),
])

# --- Chemistry: Year 9 ---
block('AC9S9U06', 9, 'Chemistry', 'Chemical sciences', [
    ('Describe electrons, protons and neutrons',
     'Name the three particles in the nuclear model and where they are found.',
     'Protons and neutrons are in the nucleus. Electrons are outside the nucleus.',
     ['AC9S8U06.2']),
    ('Explain how the atomic model changed',
     'Describe how evidence of electrons, protons and neutrons changed earlier atom models.',
     'The discovery of the nucleus showed that most of the atom is empty space.',
     ['AC9S9U06.1']),
    ('Describe natural radioactive decay',
     'Describe an unstable nucleus giving out radiation and changing towards a more stable atom.',
     'Some carbon atoms decay and give out radiation over time.',
     ['AC9S9U06.2']),
    ('Link decay to a more stable atom',
     'Explain that decay continues until a more stable nucleus is formed.',
     'A radioactive atom can become a different, more stable atom after decay.',
     ['AC9S9U06.3']),
])

block('AC9S9U07', 9, 'Chemistry', 'Chemical sciences', [
    ('Describe a reaction as atom rearrangement',
     'Describe reactants rearranging into products.',
     'Methane and oxygen rearrange to form carbon dioxide and water.',
     ['AC9S8U07.4']),
    ('Write a word equation',
     'Write reactants and products in words.',
     'hydrogen + oxygen → water',
     ['AC9S9U07.1']),
    ('Balance a simple chemical equation',
     'Balance a simple equation so each kind of atom is conserved.',
     '2H2 + O2 → 2H2O',
     ['AC9S9U07.2', 'AC9M7A03.1']),
    ('Use conservation of mass in a reaction',
     'Explain that the total mass of products equals the total mass of reactants in a closed system.',
     'If 4 g of hydrogen reacts with 32 g of oxygen, 36 g of water forms.',
     ['AC9S9U07.3', 'AC9M7N08.2']),
])

# --- Physics: Year 10 ---
block('AC9S10U05', 10, 'Physics', 'Physical sciences', [
    ('State Newton’s first law',
     'State that an object stays at rest or moves at constant velocity unless a net force acts.',
     'A puck on ice keeps sliding if friction is very small.',
     ['AC9S7U04.3']),
    ('State Newton’s second law',
     'State that net force equals mass times acceleration.',
     'A 2 kg trolley with a 6 N net force accelerates at 3 m/s².',
     ['AC9S10U05.1', 'AC9M8A02.2']),
    ('State Newton’s third law',
     'State that forces come in equal and opposite pairs between two objects.',
     'When you push a wall, the wall pushes back on you.',
     ['AC9S10U05.1']),
    ('Calculate force, mass or acceleration',
     'Use F = ma to find an unknown force, mass or acceleration.',
     'A 4 kg object accelerating at 2 m/s² needs a 8 N net force.',
     ['AC9S10U05.2', 'AC9M8A02.2']),
])

# --- Chemistry: Year 10 ---
block('AC9S10U06', 10, 'Chemistry', 'Chemical sciences', [
    ('Relate atomic structure to the periodic table',
     'Explain that elements are arranged by atomic number and electron structure.',
     'Sodium and potassium sit in the same group because they have similar outer electrons.',
     ['AC9S9U06.2']),
    ('Describe groups and periods',
     'Describe a group as a column and a period as a row.',
     'The noble gases form the last group on the right.',
     ['AC9S10U06.1']),
    ('Link electron arrangement to properties',
     'Explain a simple property trend from the number of outer electrons.',
     'Metals on the left tend to lose outer electrons.',
     ['AC9S10U06.2']),
    ('Predict a property from periodic position',
     'Predict reactivity or bonding tendency from an element’s place in the table.',
     'Fluorine is highly reactive because it needs one more outer electron.',
     ['AC9S10U06.3']),
])

block('AC9S10U07', 10, 'Chemistry', 'Chemical sciences', [
    ('Identify a synthesis reaction',
     'Recognise two or more substances combining to form one product.',
     'Iron and sulfur can combine to form iron sulfide.',
     ['AC9S9U07.3']),
    ('Identify a decomposition reaction',
     'Recognise one substance breaking into two or more products.',
     'Water can be split into hydrogen and oxygen.',
     ['AC9S10U07.1']),
    ('Identify a displacement reaction',
     'Recognise a more reactive element replacing a less reactive element in a compound.',
     'Zinc can displace copper from copper sulfate solution.',
     ['AC9S10U07.1']),
    ('Describe factors that affect reaction rate',
     'Describe how temperature, concentration, surface area or a catalyst changes how fast a reaction proceeds.',
     'Powdered chalk reacts faster with acid than a large lump of chalk.',
     ['AC9S10U07.2', 'AC9S8U07.2']),
])
