// Alert for Login Page
function showLoginMessage(event) {
    event.preventDefault();
    alert("Login successful! 🎉 Welcome back to Her Carrier Hub 💼");
  }
  
  // Alert for Sign Up Page
  function showSignupMessage(event) {
    event.preventDefault();
    alert("Account created successfully! 🌸 Welcome to Her Carrier Hub 💕");
  }
  
  // Alert for Contact Page
  function showContactMessage(event) {
    event.preventDefault();
    alert("Thanks for reaching out! 💌 We’ll get back to you soon.");
  }

  function showContactMessage(e) {
  e.preventDefault();
  alert("Thanks for reaching out! 💌 We'll get back to you soon.");
}

// Optional login/signup handlers (if used)
function showLoginMessage(e) { e.preventDefault(); alert("Login successful! 🎉"); }
function showSignupMessage(e) { e.preventDefault(); alert("Account created! 🌸"); }