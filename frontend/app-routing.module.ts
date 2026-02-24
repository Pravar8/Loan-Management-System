import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';

// Match these imports to the ones you fixed in Step 1
import { SignInComponent } from './SignIn/SignIn.component';
import { SignUpComponent } from './SignUp/SignUp.component';
import { DashboardComponent } from './Dashboard/Dashboard.component';
import { NewApplicationComponent } from './New_application/New_application.component';
import { ResetPasswordComponent } from './reset-password/reset-password.component';
import { AllApplicationsComponent } from './AllApplications/AllApplications.component';
import { PersonalInfoComponent } from './PersonalInfo/PersonalInfo.component';


const routes: Routes = [
  { path: '', redirectTo: 'signin', pathMatch: 'full' },
  { path: 'signin', component: SignInComponent },
  { path: 'signup', component: SignUpComponent },
  { path: 'dashboard', component: DashboardComponent },
  { path: 'all-applications', component: AllApplicationsComponent },
  { path: 'personal-info', component: PersonalInfoComponent },
  { path: 'new-application', component: NewApplicationComponent },
  { path: 'reset-password', component: ResetPasswordComponent },
  // Wildcard route to catch unknown paths and redirect to signin
  { path: '**', redirectTo: 'signin' }
];
@NgModule({
  imports: [RouterModule.forRoot(routes)],
  exports: [RouterModule]
})
export class AppRoutingModule { }