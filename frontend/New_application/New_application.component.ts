import { Component, OnInit } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Router } from '@angular/router';

@Component({
  selector: 'app-new-application',
  templateUrl: './New_application.component.html',
  styleUrls: ['./New_application.component.css'],
})
export class NewApplicationComponent implements OnInit {

  currentStep: number = 1;

  // Centralized Data Model
  application: any = this.getEmptyApplication();
  
  hasDraft = false;
  savingDraft = false;
  isSubmitting = false;
  validationErrors: { [key: string]: string } = {};

  private readonly BASE_URL = 'http://127.0.0.1:8000/loan';

  constructor(private http: HttpClient, private router: Router) {}

  ngOnInit(): void {
    this.loadDraft();
  }

  private getEmptyApplication() {
    return {
      username: localStorage.getItem('username') || '',
      firstName: '', lastName: '', email: '', phone: '',
      loanAmount: null, loanType: '', reason: '',
      rateOfInterest: null, branch: '', processingFees: null,
      aadhar_number: '', pan_number: '', annual_income: null
    };
  }

  private getHeaders() {
    const token = localStorage.getItem('token');
    return new HttpHeaders({ 'Authorization': `Bearer ${token}` });
  }

  // --- LOGIC ---

  isFormValid(): boolean {
    const app = this.application;

    // 1. Check Identity
    const hasNames = !!(app.firstName?.trim() && app.lastName?.trim());

    // 2. Check Contact 
    const hasContact = !!(app.email?.trim() && app.phone?.toString().trim());

    // 3. Check Loan Info 
    const hasLoanInfo = !!(app.loanType && app.branch?.trim());

    // 4. Check Financials (Handle potential string inputs from form)
    const amount = Number(app.loanAmount);
    const hasFinancials = amount >= 400000 && 
                          app.rateOfInterest != null && 
                          app.processingFees != null;

    // Verbose Console Warnings for Debugging
    if (!hasNames) console.warn("Validation Failed: Names missing");
    if (!hasContact) console.warn("Validation Failed: Contact info missing");
    if (!hasLoanInfo) console.warn("Validation Failed: Loan type or Branch missing");
    if (!hasFinancials) console.warn("Validation Failed: Financials invalid (Min ₹4L required)");

    return hasNames && hasContact && hasLoanInfo && hasFinancials;
  }

  /**
   * FIXED: Transitions between steps within the same component
   * instead of navigating to a new URL.
   */
  goToPersonalInfo(): void {
    if (this.isFormValid()) {
      // Move to the Verification Step (Step 2)
      this.currentStep = 2;
      window.scrollTo(0, 0); // Scroll to top for better UX
    } else {
      alert('Please complete all fields correctly (Minimum Loan: ₹4,00,000).');
    }
  }

  finalSubmit(): void {
    if (this.isSubmitting) return;

    const aadhar = this.application.aadhar_number;
    const pan = this.application.pan_number?.toUpperCase();

    // Regex Checkers
    if (!/^\d{12}$/.test(aadhar)) return alert("Aadhar must be exactly 12 digits.");
    if (!/^[A-Z]{5}[0-9]{4}[A-Z]{1}$/.test(pan)) return alert("Invalid PAN format (e.g., ABCDE1234F).");

    this.isSubmitting = true;
    
    // PAN should be uppercase 
    this.application.pan_number = pan;

    this.http.post(`${this.BASE_URL}/submit`, this.application, { headers: this.getHeaders() })
      .subscribe({
        next: () => {
          alert('Application Submitted Successfully!');
          localStorage.removeItem('pendingApplication');
          this.router.navigate(['/dashboard']);
        },
        error: (err) => {
          this.isSubmitting = false;
          alert(err.error?.detail || 'Submission failed. Please check your network.');
        }
      });
  }

onSaveDraft(): void {
  const app = this.application;

  // 1. Check if the form is completely empty
  // We check for Name, Email, or Amount to see if the user has started
  const isFormEmpty = !app.firstName?.trim() && 
                      !app.lastName?.trim() && 
                      !app.email?.trim() && 
                      (app.loanAmount === null || app.loanAmount === 0);

  if (isFormEmpty) {
    console.warn("Draft save cancelled: Form is empty.");
    return; 
  }

 //Saves data if there is any even if it is partial
  this.savingDraft = true;
  this.http.post(`${this.BASE_URL}/save-draft`, this.application, { headers: this.getHeaders() })
    .subscribe({
      next: () => {
        this.hasDraft = true;
        this.savingDraft = false;
        alert('Draft saved successfully!');
      },
      error: () => {
        this.savingDraft = false;
        alert('Error saving draft.');
      }
    });
}

  loadDraft(): void {
    const user = this.application.username;
    if (!user) return;
    this.http.get<any>(`${this.BASE_URL}/get-draft/${user}`, { headers: this.getHeaders() })
      .subscribe({
        next: (res) => {
          if (res?.has_draft) {
            // Mapping DB keys to Frontend keys for seamless loading
            this.application = { 
              ...this.application, 
              ...res.draft,
              loanAmount: res.draft.amount, 
              rateOfInterest: res.draft.roi, 
              processingFees: res.draft.fees, 
              branch: res.draft.sourcing      
            };
            this.hasDraft = true;
          }
        },
        error: (err) => {
          if (err.status !== 404) console.error("Error loading draft", err);
        }
      });
  }
}
