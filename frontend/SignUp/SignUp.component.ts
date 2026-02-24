import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';

@Component({
  selector: 'app-sign-up',
  templateUrl: './SignUp.component.html',
  styleUrls: ['./SignUp.component.css'],
})
export class SignUpComponent {   //Creates component class, export allows other files to import it 
  user = {
    first_name: '',
    last_name: '',
    username: '',
    email: '',
    password: ''
  };
  confirmPassword = ''; //Created out of the class because it is only for validation and not sent to backend

  private apiUrl = 'http://127.0.0.1:8000/signup'; //Backend point for signup

  constructor(private http: HttpClient, private router: Router) {} // Dependency Injection

  onRegister() {
    // 1. Client-side Validation
    if (this.user.password !== this.confirmPassword) {
      alert("Passwords do not match!");
      return;
    }
    

    if (!this.user.username || !this.user.email) {
      alert("Please fill in all required fields.");
      return;
    }

    console.log("Registering user:", this.user.username);

    // 2. Post to FastAPI
    this.http.post(this.apiUrl, this.user).subscribe({
      next: (response: any) => {
        alert("Registration Successful!");
        this.router.navigate(['/signin']); 
      },

      error: (err) => {
        console.error("Registration failed:", err);
        const errorMsg = err.error?.detail || "Registration failed. Please try again.";
        alert(errorMsg); 
      }
    });
  }
}