import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';

@Component({
  selector: 'app-reset-password',
  templateUrl: './reset-password.component.html',
  styleUrls: ['./reset-password.component.css'],
})
export class ResetPasswordComponent {
  resetData = {
    email: '',
    new_password: ''
  };
  confirmPassword = '';
  
  private apiUrl = 'http://127.0.0.1:8000/reset-password';

  constructor(private http: HttpClient, private router: Router) {}  // Dependency Injection

  onResetPassword(): void {
    // Check if the passwords match before proceeding
    if (this.resetData.new_password !== this.confirmPassword) {
      alert("Passwords do not match!");
      return;
    }

    console.log("Initiating password reset for:", this.resetData.email);

    this.http.post(this.apiUrl, this.resetData).subscribe({
      next: (response: any) => {
        alert(response.message);
        // If successful, redirect the user back to the Sign In page
        if (response.message === "Password updated successfully!") {
          this.router.navigate(['/signin']);
        }
      },
      error: (error) => {
        console.error("Reset Error:", error);
        alert("Backend connection failed!");
      }
    });
  }
}