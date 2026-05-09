class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I am {self.name} from section {self.section}. My favorite subject is {self.favorite_subject}."

    function addClassmate() {
      const name = document.getElementById("name").value;
      const section = document.getElementById("section").value;
      const subject = document.getElementById("subject").value;

      if (name and section and subject) {
        classmates.push({ name, section, subject });
        alert("Classmate added!");
      } else {
        alert("Please fill in all fields.");
      }
    }

    function showList() {
      const listDiv = document.getElementById("classmateList");
      listDiv.innerHTML = "";
      classmates.forEach(c => {
        const entry = document.createElement("p");
        entry.textContent = Hi! I am ${c.name} from ${c.section}. My favorite subject is ${c.subject}.;
        listDiv.appendChild(entry);
      });
    }
  </script>