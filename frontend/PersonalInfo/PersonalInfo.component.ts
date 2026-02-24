import { Component, OnInit } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Router } from '@angular/router';

@Component({
  selector: 'app-personal-info',
  templateUrl: './PersonalInfo.component.html',
  styleUrls: ['./PersonalInfo.component.css']
})
export class PersonalInfoComponent implements OnInit {
  // Holds current page fields
  personal: any = {
    firstName: '',
    lastName: '',
    panNumber: '',
    aadharNumber: '',
    annualIncome: null
  };

  isSubmitting = false;
  private readonly BASE_URL = 'http://127.0.0.1:8000/new-application';

  constructor(private http: HttpClient, private router: Router) {}

  private getHeaders() {
  const token = localStorage.getItem('token'); // Check if the key is 'token' or 'access_token'
  return new HttpHeaders({
    'Authorization': `Bearer ${token}`
    });
  }

  ngOnInit(): void {
    const saved = localStorage.getItem('pendingApplication');
    if (saved) {
      const parsed = JSON.parse(saved);
      // Populate fields if they exist in the draft
      this.personal = {
        ...this.personal,
        ...parsed
      };
    } else {
      // If no data exists, the user shouldn't be here
      this.router.navigate(['/new-application']);
    }
  }

  onSubmit(): void {
    const saved = localStorage.getItem('pendingApplication');
    if (!saved) return;

    this.isSubmitting = true;
    
    // Merge data from localStorage with the latest inputs on this page
    const finalPayload = {
      ...JSON.parse(saved),
      ...this.personal,
      name: `${this.personal.firstName} ${this.personal.lastName}`.trim()
    };

    // Construct final API-ready object
    const apiData = {
      username: finalPayload.username,
      name: finalPayload.name,
      email: finalPayload.email,
      phone: finalPayload.phone,
      amount: finalPayload.loanAmount,
      type: finalPayload.loanType,
      sourcing: finalPayload.branch,
      roi: finalPayload.rateOfInterest,
      fees: finalPayload.processingFees,
      aadharNumber: finalPayload.aadharNumber,
      panNumber: finalPayload.panNumber,
      annualIncome: finalPayload.annualIncome
    };

    const headers = new HttpHeaders({
      'Authorization': `Bearer ${localStorage.getItem('token')}`
    });

    this.http.post(`${this.BASE_URL}/submit`, apiData, { headers }).subscribe({
      next: (res) => {
        alert('Application Submitted Successfully!');
        localStorage.removeItem('pendingApplication'); // Clean up
        this.router.navigate(['/dashboard']); // GO TO DASHBOARD
      },
      
      error: (err) => {
        this.isSubmitting = false;
        console.error('Submission failed', err);
        alert('Could not register application. Please try again.');
      }
    });
    
  }

  saveAndReturn(): void {
    const saved = localStorage.getItem('pendingApplication');
    const base = saved ? JSON.parse(saved) : {};
    const updated = { ...base, ...this.personal };
    
    localStorage.setItem('pendingApplication', JSON.stringify(updated));
    this.router.navigate(['/new-application']);
  }

  cancel(): void {
    this.router.navigate(['/new-application']);
  }
}