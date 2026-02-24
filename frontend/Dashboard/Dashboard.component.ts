import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';

@Component({
  selector: 'app-dashboard',
  templateUrl: './Dashboard.component.html',
  styleUrls: ['./Dashboard.component.css']
})
export class DashboardComponent implements OnInit {
  // Properties required by the HTML Template
  username: string = 'Guest';
  issidebarOpen: boolean = false;
  
  // Property to hold the counts and lists from the backend
  dashboardData: any = {
    total: 0,
    under_review: [],
    approved: [],
    rejected: [],
    drafts: []
  };

  // Property for the list view in the template
  applications: any[] = [];

  constructor(private http: HttpClient, private router: Router) {}

  ngOnInit(): void {
    const storedUser = localStorage.getItem('username');
    if (storedUser && storedUser !== 'Guest') {
      this.username = storedUser;
      this.fetchDashboard(storedUser);
    }
  }

  // Method to fetch data from your FastAPI ORM backend
  fetchDashboard(username: string) {
    const url = `http://127.0.0.1:8000/dashboard/summary/${username}`;
    this.http.get(url).subscribe({
      next: (data: any) => {
        this.dashboardData = data;
        // Map the 'under_review' list to 'applications' so the *ngFor works
        this.applications = data.under_review || [];
      },
      error: (err) => console.error("Fetch Error:", err)
    });
  }

  // UI Methods required by the HTML Template
  togglesidebar(): void {
    this.issidebarOpen = !this.issidebarOpen;
  }

  navigateToCreate(): void {
    this.router.navigate(['/new-application']);
  }

  signOut(): void {
    localStorage.clear();
    this.router.navigate(['/signin']);
  }
}