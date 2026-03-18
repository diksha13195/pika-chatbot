def get_response(message):
    message = message.lower()

    if message == "admission process":
        return 'Choose an option:<br>' \
               '<button onclick="sendQuestion(\'Eligibility Criteria\')">Eligibility Criteria</button> ' \
               '<button onclick="sendQuestion(\'Registration Process\')">Registration Process</button>'

    elif message == "eligibility criteria":
        return '<b>Eligibility Criteria:</b><br>' \
               '- For <b>B.E. in CS, IT, ENTC, Mechanical, and Civil</b>: JEE or CET scores are required.<br>' \
               '- For <b>BCA</b>: Passing <b>12th grade with a minimum of 45%</b> (40% for reserved categories) is required.'

    elif message == "registration process":
        return '<b>Registration Process:</b><br>' \
               'You can visit the college office directly at <b>PCCoER Ravet</b> or contact:<br>' \
               '<b>+91-8237238080 / 9923413003</b> for registration details.'

    elif message == "available courses":
        return '<b>Available Courses:</b><br>' \
               '- Computer Science<br>' \
               '- Information Technology<br>' \
               '- Electronics and Telecommunication<br>' \
               '- Mechanical<br>' \
               '- Civil<br>' \
               '- BCA'

    # Intake button response
    elif message == "intake":
        return '<b>Intake Capacity:</b><br>' \
               '- Computer Engineering: 360<br>' \
               '- Information Technology: 60<br>' \
               '- Electronics and Telecommunications: 60<br>' \
               '- Mechanical Engineering: 60<br>' \
               '- Civil Engineering: 60<br>' \
               '- Bachelor of Business Administration (BBA): 120<br>' \
               '- Bachelor of Computer Application (BCA): 120'

    # Cutoff branches with subquestions
    elif message == "cutoff":
        return 'Select a branch to view the latest cutoff:<br>' \
               '<button onclick="sendQuestion(\'Computer Science\')">Computer Science</button> ' \
               '<button onclick="sendQuestion(\'Information Technology\')">Information Technology</button> ' \
               '<button onclick="sendQuestion(\'Electronics and Telecommunication\')">Electronics and Telecommunication</button> ' \
               '<button onclick="sendQuestion(\'Mechanical\')">Mechanical</button> ' \
               '<button onclick="sendQuestion(\'Civil\')">Civil</button> ' \
               '<button onclick="sendQuestion(\'BCA\')">BCA</button>'

    # Cutoff responses with clickable link
    elif message == "computer science":
        return '<b>Latest Cutoff for Computer Science:</b> 85% (2024)<br>' \
               '<a href="https://fe2024.mahacet.org/StaticPages/HomePage?did=475" target="_blank">More Information</a>'

    elif message == "information technology":
        return '<b>Latest Cutoff for Information Technology:</b> 83% (2024)<br>' \
               '<a href="https://fe2024.mahacet.org/StaticPages/HomePage?did=475" target="_blank">More Information</a>'

    elif message == "electronics and telecommunication":
        return '<b>Latest Cutoff for Electronics and Telecommunication:</b> 80% (2024)<br>' \
               '<a href="https://fe2024.mahacet.org/StaticPages/HomePage?did=475" target="_blank">More Information</a>'

    elif message == "mechanical":
        return '<b>Latest Cutoff for Mechanical:</b> 75% (2024)<br>' \
               '<a href="https://fe2024.mahacet.org/StaticPages/HomePage?did=475" target="_blank">More Information</a>'

    elif message == "civil":
        return '<b>Latest Cutoff for Civil:</b> 70% (2024)<br>' \
               '<a href="https://fe2024.mahacet.org/StaticPages/HomePage?did=475" target="_blank">More Information</a>'

    elif message == "bca":
        return '<b>Latest Cutoff for BCA:</b> 65% (2024)<br>' \
               '<a href="https://fe2024.mahacet.org/StaticPages/HomePage?did=475" target="_blank">More Information</a>'

    else:
        # Display inbuilt questions again
        return '⚠️ <b>Please choose the given question:</b><br>' \
               '<button onclick="sendQuestion(\'Admission Process\')">Admission Process</button> ' \
               '<button onclick="sendQuestion(\'Available Courses\')">Available Courses</button> ' \
               '<button onclick="sendQuestion(\'Cutoff\')">Cutoff</button> ' \
               '<button onclick="sendQuestion(\'Intake\')">Intake</button>'
