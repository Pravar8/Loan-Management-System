import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-all-applications',
  templateUrl: './AllApplications.component.html',
  styleUrls: ['./AllApplications.component.css']
})
export class AllApplicationsComponent implements OnInit {

  applications: any[] = [];
  filteredApplications: any[] = [];
  

  private readonly apiUrl = 'http://127.0.0.1:8000/api/'; 

  constructor(private http: HttpClient) {}

  ngOnInit(): void {
    this.fetchApplications();
  }

  fetchApplications(): void {
    this.http.get<any>(this.apiUrl).subscribe({
      next: (response) => {
        // Extract the list from the { total: X, applications: [] } dictionary
        this.applications = response.applications || response; 
        this.filteredApplications = [...this.applications];
      },
      error: (error) => {
        console.error('Fetch Error:', error);
      }
    });
  }

  // Example filter method if you have a search bar
  onSearch(event: any): void {
    const searchTerm = event.target.value.toLowerCase();
    this.filteredApplications = this.applications.filter(app => 
      app.name.toLowerCase().includes(searchTerm) || 
      app.username.toLowerCase().includes(searchTerm)
    );
  }
}