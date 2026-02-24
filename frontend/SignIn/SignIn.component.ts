import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http'; 
import { Router } from '@angular/router'; 

@Component({
  selector: 'app-sign-in',
  templateUrl: './SignIn.component.html',
  styleUrls: ['./SignIn.component.css']
})
export class SignInComponent {
  credentials = { username: '', password: '' };
  isLoading: boolean = false;
  errorMessage: string = '';

  private readonly apiUrl = 'http://127.0.0.1:8000/signin'; 

  constructor(
    private http: HttpClient, 
    private router: Router
  ) {}

  onLogin(): void {
    if (!this.credentials.username || !this.credentials.password) {
      this.errorMessage = "Please enter both username and password.";
      return;
    }

    this.isLoading = true;
    this.errorMessage = '';

    // OPTIMIZATION: Clear old data to prevent "Guest Account" or "Undefined" glitches
    localStorage.clear();

    this.http.post<any>(this.apiUrl, this.credentials).subscribe({
      next: (response) => {
        this.isLoading = false;
        console.log('Login successful:', response.username);

        if (response && response.access_token) {
          // Standardizing keys used across the app
          localStorage.setItem('token', response.access_token);
          localStorage.setItem('username', response.username);
          localStorage.setItem('activeUser', response.username); // Matches NewApplicationComponent
          
          this.router.navigate(['/dashboard']);
        } else {
          this.errorMessage = "Session could not be established. Please try again.";
        }
      },
      error: (err) => {
        this.isLoading = false;
        // Handling FastAPI 401 or 500 errors gracefully
        this.errorMessage = err.error?.detail || "Invalid username or password.";
        console.error('Login error:', err);
      }
    });
  }
}