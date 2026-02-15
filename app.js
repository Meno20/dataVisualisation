// Initialize Firebase (done in webconfig.js)

// Get reference to the my form
const form = document.getElementById('myForm');
const database = firebase.database();
const dataList = document.getElementById('dataList'); // variable (div) to display user entries

// Function to fetch and display all form data saved in database(firebase)
function fetchData() {
  database.ref('formData').once('value', (snapshot) => {
    dataList.innerHTML = ''; // Clear previous content
    snapshot.forEach((childSnapshot) => {
      const data = childSnapshot.val();
      displayDataset(data);
    });
  });
}

// Function to display a single dataset
function displayDataset(data) {
  const listItem = document.createElement('li');
  listItem.innerHTML = `
    <strong>New Information:</strong> ${data.newInformation} <br>
    <strong>Year:</strong> ${data.year} <br>
    <strong>Is Credible:</strong> ${data.isCredible ? 'Yes' : 'No'}
    <hr>
  `;
  dataList.appendChild(listItem);
}

// Form submit event listener
form.addEventListener('submit', function (event) {
  event.preventDefault(); // Prevent default form submission

  // Getting form data entered
  const input1Value = document.getElementById('input1').value;
  const input2Value = document.getElementById('input2').value;
  const input3Value = document.getElementById('input3').checked;

  // Validate inputs
  if (!input1Value || !input2Value) {
    alert('Please fill out all fields!');
    return;
  }

  // Display the data before saving
  displayDataset({ newInformation: input1Value, year: input2Value, isCredible: input3Value });

  // Save the data to Firebase
  database.ref('formData').push({
    newInformation: input1Value,
    year: input2Value,
    isCredible: input3Value,
  }).then(() => {
    document.getElementById('message').textContent = "Information submitted successfully!";
    form.reset();
    fetchData(); // Refresh the list after saving
  }).catch((error) => {
    document.getElementById('message').textContent = "Error: " + error.message;
  });
});

// Fetch data from database when the page loads
 fetchData();
