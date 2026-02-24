import { NgModule } from '@angular/core';
import { BrowserModule } from '@angular/platform-browser';
import { HttpClientModule, HTTP_INTERCEPTORS } from '@angular/common/http';
import { FormsModule } from '@angular/forms'; 

import { AppRoutingModule } from './app-routing.module';
import { AppComponent } from './app.component';
import { SignInComponent } from './SignIn/SignIn.component'; 
import { SignUpComponent } from './SignUp/SignUp.component';
import { DashboardComponent } from './Dashboard/Dashboard.component';
import { NewApplicationComponent } from './New_application/New_application.component';
import { ResetPasswordComponent } from './reset-password/reset-password.component';
import { AllApplicationsComponent } from './AllApplications/AllApplications.component';
import { PersonalInfoComponent } from './PersonalInfo/PersonalInfo.component';

// Verify this path matches your folder structure!
import { AuthInterceptor } from './interceptors/auth.interceptor'; 

@NgModule({
  declarations: [
    AppComponent,
    SignInComponent,
    SignUpComponent,
    DashboardComponent,
    NewApplicationComponent,
    ResetPasswordComponent,
    AllApplicationsComponent,
    PersonalInfoComponent
  ],
  imports: [
    BrowserModule,
    AppRoutingModule,
    HttpClientModule, // Required for FastAPI communication
    FormsModule       // Required for [(ngModel)]
  ],
  providers: [
    {
      provide: HTTP_INTERCEPTORS,
      useClass: AuthInterceptor,
      multi: true // Essential for the token to be sent to FastAPI
    }
  ],
  bootstrap: [AppComponent] 
})
export class AppModule { }