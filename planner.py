from js import document

def generate():
    name = document.getElementById("name").value
    role = document.getElementById("role").value
    hours = int(document.getElementById("hours").value)

    plan = f"""
    <div class='card p-3 bg-light text-dark'>
        <h4>Good day, {name}! 😊</h4>
        <p><b>Role:</b> {role}</p>
        <ul>
            <li>🌅 Morning: Study / Work</li>
            <li>☕ Break</li>
            <li>📚 Focus Session</li>
            <li>🎧 Free Time</li>
            <li>🌙 Sleep</li>
        </ul>
        <p>💪 Stay consistent and disciplined!</p>
    </div>
    """

    document.getElementById("output").innerHTML = plan

generate()
