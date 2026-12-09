# Testing

Repose Spa & Wellness was tested throughout development to verify functionality, validation, responsiveness, accessibility and payment behaviour.

Testing was carried out both locally and on the deployed Heroku application. Particular attention was given to the multi-step booking process, membership functionality, authentication, Stripe Checkout, and CRUD functionality.

The application also includes customer-facing booking management features, allowing authenticated users to reschedule and cancel their own bookings.

The deployed website can be viewed here:

- [Repose Spa & Wellness Live Site](https://repose-cff44b1bb103.herokuapp.com/)

---


## Table of Contents

- [Manual Feature Testing](#manual-feature-testing)
- [CRUD Testing](#crud-testing)
  - [Admin CRUD](#admin-crud)
  - [User CRUD](#user-crud)
- [Stripe Payment Testing](#stripe-payment-testing)
- [Responsive Design Testing](#responsive-design-testing)
- [Browser Compatibility](#browser-compatibility)
- [Accessibility Testing](#accessibility-testing)
- [Code Validation](#code-validation)
- [Lighthouse Testing](#lighthouse-testing)
- [Deployment Testing](#deployment-testing)
- [Automated Testing](#automated-testing)


---

## Manual Feature Testing

The following manual tests cover the main user stories documented in README.md, including visitor navigation, authentication, bookings, membership benefits and administrative functionality.

### Public Navigation and Content

| Feature | Test | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Open Home page | Visit the deployed website | Hero content, navigation and feature cards are displayed | Worked as expected | Pass |
| Open About page | Select **About Us** | About content and hero section are displayed | Worked as expected | Pass |
| Open Treatments page | Select **Treatments** | Active treatments are displayed under the correct categories | Worked as expected | Pass |
| Open Packages page | Select **Packages** | Active packages and their inclusions are displayed | Worked as expected | Pass |
| Open Membership page | Select **Membership** | Membership price and benefits are displayed | Worked as expected | Pass |
| Open booking flow | Select **Book Now** | First booking step opens | Worked as expected | Pass |
| Navigate using feature cards | Select a Home page feature card | The corresponding page opens | Worked as expected | Pass |
| Invalid URL | Visit a URL that does not exist | Custom 404 page is displayed | Worked as expected on deployed site | Pass |
| Return from 404 page | Select **Return to Home** | User returns to the Home page | Worked as expected | Pass |

### Navigation

| Feature | Test | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Desktop navigation | View the site above the navigation breakpoint | Full navigation is displayed horizontally | Worked as expected | Pass |
| Mobile navigation | View the site below the navigation breakpoint | Hamburger button replaces desktop navigation | Worked as expected | Pass |
| Open hamburger menu | Select the hamburger button | Mobile navigation becomes visible | Worked as expected | Pass |
| Close hamburger menu | Select the button again | Menu closes and icon returns to hamburger state | Worked as expected | Pass |
| `aria-expanded` | Open and close mobile navigation | Value switches between `true` and `false` | Worked as expected | Pass |
| Logged-out navigation | Visit while logged out | Login and Register options are displayed | Worked as expected | Pass |
| Logged-in navigation | Log in successfully | My Account and Logout replace visitor account links | Worked as expected | Pass |

**Test Evidence:**

| Logged-out navigation | Logged-in navigation |
|:---:|:---:|
| <a href="documentation/testing/navigation-logged-out.png"><img src="documentation/testing/navigation-logged-out.png" alt="Navigation displayed for logged-out visitors" width="450"></a> | <a href="documentation/testing/navigation-logged-in.png"><img src="documentation/testing/navigation-logged-in.png" alt="Navigation displayed for authenticated users" width="450"></a> |

### Authentication

| Feature | Test | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Open Registration page | Select **Register** | Registration form opens | Worked as expected | Pass |
| Register valid account | Submit valid account details | Account is created successfully | Worked as expected | Pass |
| Duplicate email | Register using an email already connected to an account | Validation prevents duplicate email registration | Worked as expected | Pass |
| Required registration fields | Submit incomplete form | Validation feedback is displayed | Worked as expected | Pass |
| Password mismatch | Enter different passwords | Account is not created and validation feedback is shown | Worked as expected | Pass |
| Open Login page | Select **Login** | Login form opens | Worked as expected | Pass |
| Valid login | Submit correct username and password | User is authenticated | Worked as expected | Pass |
| Invalid login | Submit incorrect credentials | Login fails and validation feedback is displayed | Worked as expected | Pass |
| Logout | Select **Logout** | Authenticated session ends | Worked as expected | Pass |
| Membership registration redirect | Start membership purchase while logged out and register | User is returned to the membership process after registration | Worked as expected | Pass |

**Test Evidence:**

| Duplicate Email Validation | Invalid Login Credentials |
|:---:|:---:|
| <a href="documentation/testing/auth-duplicate-email.png"><img src="documentation/testing/auth-duplicate-email.png" alt="Registration form displaying duplicate email validation" width="450"></a> | <a href="documentation/testing/auth-invalid-login.png"><img src="documentation/testing/auth-invalid-login.png" alt="Login form displaying invalid credentials error" width="450"></a> |

### Booking Flow

#### Booking Step One

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Open booking page | Spa Access, Treatment and Package options are available to eligible users | Worked as expected | Pass |
| Select Spa Access | No treatment or package selection is required | Worked as expected | Pass |
| Select Treatment | Treatment field becomes visible | Worked as expected | Pass |
| Select Package | Package field becomes visible | Worked as expected | Pass |
| Switch booking type | Irrelevant service field is hidden | Worked as expected | Pass |
| Continue with valid Spa Access selection | User continues to booking details | Worked as expected | Pass |
| Continue with valid Treatment selection | Selected treatment is stored and user continues | Worked as expected | Pass |
| Continue with valid Package selection | Selected package is stored and user continues | Worked as expected | Pass |
| Treatment without selecting treatment | Form prevents progression | Worked as expected | Pass |
| Package without selecting package | Form prevents progression | Worked as expected | Pass |
| Active member opens booking | Spa Access option is excluded because it is included in membership | Worked as expected | Pass |
| Inactive treatments and packages | Verify that inactive services cannot be selected or submitted | Worked as expected | Pass |

**Test Evidence:**

| Required Treatment Selection |
|:---:|
| <a href="documentation/testing/booking-treatment-validation.png"><img src="documentation/testing/booking-treatment-validation.png" alt="Booking form validation when no treatment is selected" width="450"></a> |

#### Booking Details

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Select valid future date | Date is accepted | Worked as expected | Pass |
| Select past date | Submission is rejected | Worked as expected | Pass |
| Manually submit past date | Backend validation rejects the date | Worked as expected | Pass |
| Select valid time | Booking can continue | Worked as expected | Pass |
| Select invalid past same-day time | Backend validation rejects the time | Worked as expected | Pass |
| Spa Access booking | Valid spa time slots are displayed | Worked as expected | Pass |
| Treatment booking | Appropriate treatment time options are displayed | Worked as expected | Pass |
| Package booking | Time options reflect the selected package | Worked as expected | Pass |
| Standard guest selection | Valid guest quantities can be selected | Worked as expected | Pass |
| Repose for Two package | Only 2, 4 or 6 guests can be selected | Worked as expected | Pass |
| Full date input | Clicking the date field opens the browser date picker where supported | Worked as expected | Pass |

**Test Evidence:**

| Invalid Same-Day Booking Time |
|:---:|
| <a href="documentation/testing/booking-invalid-time.png"><img src="documentation/testing/booking-invalid-time.png" alt="Validation preventing a booking for a time that has already passed" width="450"></a> |

#### Guest Details

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Guest booking | User can enter required guest/contact information | Worked as expected | Pass |
| Logged-in booking | Existing account information is pre-filled where applicable | Worked as expected | Pass |
| Missing required information | Form submission is prevented | Worked as expected | Pass |
| Valid information | User continues to Booking Review | Worked as expected | Pass |

#### Booking Review

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Review booking | Correct service, date, time and guest quantity are displayed | Worked as expected | Pass |
| Spa Access price | Total reflects guest quantity | Worked as expected | Pass |
| Treatment price | Total reflects treatment price and guest quantity | Worked as expected | Pass |
| Package price | Correct package quantity is calculated from guest quantity | Worked as expected | Pass |
| Active member treatment | 15% discount is applied to eligible standalone treatment | Worked as expected | Pass |
| Member treatment guest quantity | Active member can only book one guest for discounted treatment | Worked as expected | Pass |
| Active member package | Package remains at full price | Worked as expected | Pass |
| Continue to payment | Stripe Checkout opens | Worked as expected | Pass |
| Cancel before payment | User can return without completing payment | Worked as expected | Pass |

**Test Evidence:**

| Membership Discount Applied |
|:---:|
| <a href="documentation/testing/booking-member-discount.png"><img src="documentation/testing/booking-member-discount.png" alt="Booking review showing the 15 percent membership treatment discount" width="450"></a> |

### Membership Testing

| Feature | Test | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Membership information | Open Membership page | Price and membership benefits are displayed | Worked as expected | Pass |
| Logged-out membership purchase | Select membership purchase while logged out | User is directed to register/login | Worked as expected | Pass |
| Membership intent preserved | Register after selecting membership | User returns to membership process | Worked as expected | Pass |
| Start membership payment | Authenticated non-member selects membership purchase | Stripe Checkout opens with membership payment | Worked as expected | Pass |
| Successful membership payment | Complete Stripe Checkout | Membership becomes active for the authenticated account | Worked as expected | Pass |
| Membership record | View user in Django Admin | Membership start/end dates and active status are stored | Worked as expected | Pass |
| My Account membership | Open My Account as active member | Membership status and dates are displayed | Worked as expected | Pass |
| Membership page as active member | Revisit Membership page | Purchase CTA is replaced by account/membership link | Worked as expected | Pass |
| Member spa booking | Open booking as active member | Paid Spa Access option is unavailable | Worked as expected | Pass |
| Member treatment discount | Book standalone treatment | 15% discount is applied | Worked as expected | Pass |
| Member multi-guest treatment | Attempt to book multiple treatment guests | Booking is restricted to one guest | Worked as expected | Pass |
| Member package | Book a spa package | Package remains at standard price | Worked as expected | Pass |
| Duplicate membership purchase | Attempt to start a new membership checkout as an active member | User is redirected to Membership without creating a new Stripe Checkout Session | Worked as expected| Pass |


**Test Evidence:**

| Active Membership Details |
|:---:|
| <a href="documentation/testing/membership-account-status.png"><img src="documentation/testing/membership-account-status.png" alt="My Account displaying active membership status and validity dates" width="450"></a> |

### My Account

| Feature | Test | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Access while logged out | Attempt to access My Account | User is redirected to Login | Worked as expected | Pass |
| Access while logged in | Open My Account | Account page is displayed | Worked as expected | Pass |
| Upcoming bookings | Create a paid future booking | Booking appears in upcoming bookings | Worked as expected | Pass |
| Previous bookings | View a booking with a past date | Booking appears in previous bookings | Worked as expected | Pass |
| Today's booking | View a confirmed booking scheduled for later today, before its start time | Booking remains in Upcoming Bookings until its scheduled start time | Worked as expected | Pass |
| Membership status | Open as active member | Membership dates and status are displayed | Worked as expected | Pass |
| No membership | Open as non-member | Membership CTA is displayed | Worked as expected | Pass |
| Reschedule button | View an eligible upcoming booking | A Reschedule button is displayed for the booking | Worked as expected | Pass |
| Cancel booking button | View an eligible upcoming booking | A Cancel button is displayed for the booking | Worked as expected | Pass |
| Cancellations section | Open My Account after cancelling a booking | The cancelled booking is displayed in the Cancellations section | Worked as expected | Pass |
| Cancelled booking status | View a cancelled booking in My Account | The cancellation status is displayed correctly | Worked as expected | Pass |
| Today's future booking | View a booking scheduled for later today | Booking appears under Upcoming Bookings with Reschedule and Cancel buttons | Worked as expected | Pass |
| Today's started booking | View a booking whose start time has passed today | Booking appears under Previous Bookings without Reschedule or Cancel buttons | Worked as expected | Pass |


**Test Evidence:**

| Upcoming Bookings | Booking Cancellations |
|:---:|:---:|
| <a href="documentation/testing/account-upcoming-bookings.png"><img src="documentation/testing/account-upcoming-bookings.png" alt="Upcoming booking with Reschedule and Cancel buttons" width="400"></a> | <a href="documentation/testing/account-cancellations.png"><img src="documentation/testing/account-cancellations.png" alt="Cancelled bookings displaying their cancellation and refund status" width="400"></a> |

---

## CRUD Testing

The application provides CRUD functionality through both Django Admin and the customer-facing interface.

Users can create bookings through the multi-step booking process. Authenticated users can also view, reschedule and cancel their own bookings directly from My Account.

Booking cancellations retain relevant records for payment and refund history rather than permanently removing them from the database.

### Admin CRUD

Django Admin provides administrative CRUD functionality for treatments, packages, bookings and memberships. These operations were tested using temporary records to verify that data could be created, retrieved, updated and deleted successfully.

### Treatment CRUD

| Operation | Test | Expected Result | Status |
|---|---|---|---|
| Create | Add a new Treatment through Django Admin | New treatment is saved and can appear on the Treatments page when active | Pass |
| Read | Open the Treatment list/detail in Admin | Existing treatment information is displayed | Pass |
| Update | Change treatment details | Updated information is saved and reflected on the website | Pass |
| Delete | Delete a test treatment through Django Admin | Treatment record is removed | Pass |

### Package CRUD

| Operation | Test | Expected Result | Status |
|---|---|---|---|
| Create | Add a new Package through Django Admin | New package is saved and can appear on the Packages page when active | Pass |
| Read | Open Package records | Existing package data is displayed | Pass |
| Update | Change package details or inclusions | Changes are saved and reflected on the website | Pass |
| Delete | Delete a test package | Package record is removed | Pass |

### Booking CRUD

| Operation | Test | Expected Result | Status |
|---|---|---|---|
| Create | Create a booking through the customer booking flow | Booking record is created | Pass |
| Read | View booking through My Account/Admin | Booking data is displayed | Pass |
| Update | Update a booking record through Django Admin | Changes are saved | Pass |
| Delete | Delete a test booking through Django Admin | Booking record is removed | Pass |

### Membership CRUD

| Operation | Test | Expected Result | Status |
|---|---|---|---|
| Create | Complete a successful membership payment or create a test record in Admin | Membership record is created | Pass |
| Read | Open membership through My Account/Admin | Membership information is displayed | Pass |
| Update | Update test membership data through Admin | Changes are saved | Pass |
| Delete | Delete a test membership record through Admin | Membership record is removed | Pass |


### User CRUD

The customer-facing interface allows users to create bookings and authenticated users to view and manage their own bookings.

The following tests verify booking creation, retrieval, rescheduling and cancellation, including form validation, authentication and ownership restrictions.

#### Create & Read – Booking

| Test | Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Create booking | Complete the booking process with valid details | A booking record is created successfully | Worked as expected | Pass |
| Read upcoming booking | Open My Account after a successful booking payment | The booking appears under Upcoming Bookings | Worked as expected | Pass |
| Read previous booking | Open My Account with a past booking | The booking appears under Previous Bookings | Worked as expected | Pass |
| Booking ownership | Log in with another user account | Another user's bookings are not displayed | Worked as expected | Pass |

**Test Evidence:**

| Upcoming Bookings | Previous Bookings |
|:---:|:---:|
| <a href="documentation/testing/account-upcoming-bookings.png"><img src="documentation/testing/account-upcoming-bookings.png" alt="Upcoming bookings displayed in My Account" width="320"></a> | <a href="documentation/testing/account-previous-bookings.png"><img src="documentation/testing/account-previous-bookings.png" alt="Previous bookings displayed in My Account" width="550"></a> |


#### Update – Booking Rescheduling

| Test | Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Open reschedule form | Select Reschedule for an eligible upcoming booking | The rescheduling form opens with the booking details | Worked as expected | Pass |
| Successful rescheduling | Change the date and time to valid future values | Changes are saved and displayed in My Account | Worked as expected | Pass |
| Past date validation | Attempt to reschedule to a past date | Validation prevents the update | Worked as expected | Pass |
| Invalid time validation | Attempt to select an invalid booking time | Validation prevents the update | Worked as expected | Pass |
| Past booking restriction | Check a previous booking and attempt to access its rescheduling URL directly | No Reschedule button is displayed, and direct URL access does not allow the booking to be modified | No Reschedule button was displayed; direct URL access returned HTTP 404 | Pass |
| Authentication | Access the rescheduling URL while logged out | User is redirected to Login | Redirected to Login as expected | Pass |
| Booking ownership | Attempt to reschedule another user's booking | Access is denied and the booking remains unchanged | Access denied; booking remained unchanged | Pass |


**Test Evidence:**

| Reschedule Booking Form | Successful Rescheduling |
|:---:|:---:|
| <a href="documentation/testing/crud-reschedule.png"><img src="documentation/testing/crud-reschedule.png" alt="Form for rescheduling an existing booking" width="450"></a> | <a href="documentation/testing/crud-reschedule-success.png"><img src="documentation/testing/crud-reschedule-success.png" alt="Django success message confirming the booking was rescheduled" width="450"></a> |

#### Delete – Booking Cancellation

When a user cancels an eligible booking, the original Booking record is deleted and a separate CancellationRecord is created to preserve the relevant booking details, cancellation history and refund information.

The cancelled booking is removed from Upcoming Bookings, while its cancellation and refund status remain available under Cancellations in My Account.


| Test | Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Open cancellation confirmation | Select Cancel for an eligible upcoming booking | A confirmation page displays the booking details | Worked as expected | Pass |
| Cancel without confirming | Leave the confirmation page without submitting the cancellation | The booking remains unchanged | Worked as expected | Pass |
| Final cancellation confirmation | Click the cancellation button on the confirmation page | An additional confirmation dialog appears before the cancellation is submitted | Confirmation dialog displayed as expected | Pass |
| Successful cancellation | Accept the final confirmation dialog | Booking is cancelled and removed from Upcoming Bookings | Worked as expected | Pass |
| Cancellation history | Open My Account after cancelling | The cancelled booking appears under Cancellations | Worked as expected | Pass |
| Cancellation status | View the cancelled booking | The correct cancellation status is displayed | Worked as expected | Pass |
| Booking ownership | Attempt to cancel another user's booking | Access is denied and the booking remains unchanged | Direct URL access returned HTTP 404; booking remained unchanged | Pass |
| Authentication | Access booking cancellation while logged out | User is redirected to Login | Redirected to Login as expected | Pass |

**Test Evidence:**

| Cancellation Confirmation | Final Confirmation Dialog | Successful Cancellation | Cancellation History |
|:---:|:---:|:---:|:---:|
| <a href="documentation/testing/crud-cancel-confirmation.png"><img src="documentation/testing/crud-cancel-confirmation.png" alt="Confirmation page displaying booking details before cancellation" width="230"></a> | <a href="documentation/testing/cancel-dialog.png"><img src="documentation/testing/cancel-dialog.png" alt="Final confirmation dialog asking the user to confirm the booking cancellation" width="230"></a> | <a href="documentation/testing/crud-cancel-success.png"><img src="documentation/testing/crud-cancel-success.png" alt="Success message confirming the booking cancellation" width="230"></a> | <a href="documentation/testing/account-cancellations.png"><img src="documentation/testing/account-cancellations.png" alt="Cancelled booking and its status displayed in My Account" width="230"></a> |


Refund processing and Stripe-related cancellation outcomes are documented separately under Stripe Payment Testing.

---

## Stripe Payment Testing

Stripe is configured in **test mode**, so no real payments are processed.

### Successful Booking Payment

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Continue from Booking Review | Stripe Checkout Session opens | Worked as expected | Pass |
| Complete valid test payment | Stripe confirms successful payment | Worked as expected | Pass |
| Return to success page | Booking confirmation is displayed | Worked as expected | Pass |
| Check database | Booking changes from `pending` to `paid` | Worked as expected | Pass |
| Check My Account | Paid booking appears for authenticated user | Worked as expected | Pass |


**Test Evidence:**

| Successful Booking Payment | Booking Payment Status in Django Admin |
|:---:|:---:|
| <a href="documentation/testing/stripe-success.png"><img src="documentation/testing/stripe-success.png" alt="Successful Stripe test payment confirmation in Repose" width="350"></a> | <a href="documentation/testing/stripe-booking-paid.png"><img src="documentation/testing/stripe-booking-paid.png" alt="Django Admin showing a booking with payment status Paid" width="350"></a> |


### Declined Card Payment

Stripe Checkout handles declined payments directly on the hosted payment page.

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Submit Stripe test card that is declined | Stripe displays payment error without returning to Repose |Worked as expected | Pass |
| Retry payment | User can enter another payment method without restarting booking | Worked as expected | Pass |


**Test Evidence:**

| Insufficient Funds | Generic Card Decline | Booking Remains Pending |
|:---:|:---:|:---:|
| <a href="documentation/testing/stripe-declined.png"><img src="documentation/testing/stripe-declined.png" alt="Stripe Checkout rejecting a payment due to insufficient funds" width="270"></a> | <a href="documentation/testing/stripe-declined-2.png"><img src="documentation/testing/stripe-declined-2.png" alt="Stripe Checkout rejecting a generic declined card payment" width="270"></a> | <a href="documentation/testing/stripe-pending-admin.png"><img src="documentation/testing/stripe-pending-admin.png" alt="Django Admin showing that the booking payment status remains pending after a declined payment" width="270"></a> |


### Cancelled Payment

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Select cancel/return from Stripe Checkout | User returns to Repose cancellation flow | Worked as expected | Pass |
| Check unfinished booking in Django Admin | Booking remains `pending` and is not marked as `paid` | Booking remained `pending` | Pass |
| Check unfinished booking in My Account | Unpaid booking is not displayed as a confirmed upcoming booking | Worked as expected | Pass |

**Test Evidence:**

<p align="center">
  <img
    src="documentation/testing/stripe-cancel.png"
    alt="Cancelled Stripe test payment for a Repose booking"
    width="400"
  >
</p>


### Expired Checkout Session

Expired Stripe Checkout sessions do not automatically cancel their associated bookings. Unpaid bookings retain their `pending` status in the database, while Stripe marks the Checkout session as `expired`.

The following results were verified by retrieving an existing Checkout session through the Stripe API and checking its associated booking in the local database.

| Test | Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Expired Checkout Session | Retrieve a previously expired Checkout session | Stripe session status is `expired` | `expired` confirmed through Stripe API | Pass |
| Payment status after expiration | Check payment status of expired Checkout session | Payment remains `unpaid` | Stripe returned `unpaid` | Pass |
| Booking status after expiration | Check the associated booking in Django | Booking remains `pending` | Django returned `pending` | Pass |


### Stripe Webhook

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| `checkout.session.completed` received | Related booking or membership is processed | Worked as expected | Pass |
| `checkout.session.expired` delivery | Stripe sends the event to the configured webhook endpoint | Successfully delivered to Heroku with HTTP 200 on 8 December 2026 | Pass |
| Valid webhook signature | Event is accepted | Worked as expected | Pass |
| Invalid webhook signature | Request with an invalid Stripe signature is rejected with HTTP 400 | HTTP 400 returned; invalid webhook rejected | Pass |


**Test Evidence:**

| Completed Checkout Webhook | Expired Checkout Webhook | Invalid Webhook Signature |
|:---:|:---:|:---:|
| <a href="documentation/testing/stripe-webhook-completed.png"><img src="documentation/testing/stripe-webhook-completed.png" alt="Stripe Dashboard showing delivery of the checkout.session.completed webhook event" width="270"></a> | <a href="documentation/testing/stripe-webhook-expired.png"><img src="documentation/testing/stripe-webhook-expired.png" alt="Stripe Dashboard showing successful delivery of checkout.session.expired with HTTP 200" width="270"></a> | <a href="documentation/testing/stripe-webhook-invalid.png"><img src="documentation/testing/stripe-webhook-invalid.png" alt="Terminal showing HTTP 400 Bad Request for an invalid webhook signature" width="270"></a> |



### Membership Payment

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Start membership Checkout | £999 membership Checkout opens | Worked as expected | Pass |
| Complete valid test payment | Stripe reports successful payment | Worked as expected | Pass |
| Return to Repose | Success confirmation is displayed | Worked as expected | Pass |
| Check Membership record | Membership is linked to correct authenticated user | Worked as expected | Pass |
| Check membership validity | Start and end dates are stored | Worked as expected | Pass |

**Test Evidence:**

<p align="center">
  <img
    src="documentation/testing/membership.png"
    alt="Repose membership payment and account information"
    width="400"
  >
</p>


### Stripe Refund Testing

The following tests verify that cancelling a paid booking correctly updates the booking and processes the refund through Stripe in test mode.

| Test | Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Cancel paid booking | Cancel an eligible upcoming booking that has been paid through Stripe | Cancellation succeeds and the booking is removed from Upcoming Bookings | Worked as expected | Pass |
| Cancellation record | Check Cancellation Records in Django Admin after cancelling a paid booking | The original booking is deleted and a CancellationRecord is created | CancellationRecord was created with the correct booking and refund details | Pass |
| Stripe refund | Find the original payment in Stripe Dashboard after cancellation | A refund is recorded for the cancelled booking | Refund confirmed in Stripe Dashboard | Pass |
| Refund amount | Inspect the refund details in Stripe Dashboard | The refunded amount matches the application's refund rules | Refunded amount matched the booking amount in Django Admin | Pass |
| Cancellation history | Open My Account after cancelling the paid booking | The cancelled booking appears under Cancellations | Worked as expected | Pass |
| Refund completed successfully | Initiate a refund and verify its final status | Refund is initiated and subsequently marked as successful | Refund completed successfully and the status was updated in My Account | Pass |
| Refund failure handling | Initiate a refund that cannot be completed | Refund failure is handled and the booking displays the appropriate refund status | Refund failure was handled and the status was displayed in My Account | Pass |
| Refund requires attention | Cancel a legacy paid booking without a stored Stripe PaymentIntent ID | The application records the cancellation and displays a warning instead of confirming the refund | "Refund Requires Attention" was displayed as expected during earlier manual testing | Pass |


**Test Evidence:**

| Cancellation History | Cancelled Booking in Django Admin | Booking Amount in Django Admin |
|:---:|:---:|:---:|
| <a href="documentation/testing/refund-account-cancelled.png"><img src="documentation/testing/refund-account-cancelled.png" alt="Cancelled paid booking displayed in My Account under Cancellations" width="290"></a> | <a href="documentation/testing/refund-admin-cancelled.png"><img src="documentation/testing/refund-admin-cancelled.png" alt="Django Admin showing the booking status as cancelled" width="290"></a> | <a href="documentation/testing/refund-admin-amount.png"><img src="documentation/testing/refund-admin-amount.png" alt="Original booking amount recorded in Django Admin" width="290"></a> |

The Stripe screenshots below confirm that the refund matches the cancelled treatment and amount shown in the cancellation records above, and that the refund was successfully processed.

| Refund Created and Updated | Refund Succeeded |
|:---:|:---:|
| <a href="documentation/testing/stripe-refund-created.png"><img src="documentation/testing/stripe-refund-created.png" alt="Stripe Dashboard showing refund.created and refund.updated events with the refunded amount" width="550"></a> | <a href="documentation/testing/stripe-refund-succeeded.png"><img src="documentation/testing/stripe-refund-succeeded.png" alt="Stripe refund log confirming that the refund status is succeeded" width="400"></a> |



The screenshots below show the refund processing message displayed after cancellation and how refund statuses are updated in My Account.

The second screenshot shows two cancelled bookings with statuses **Processing** and **Succeeded**. In the third screenshot, these have changed to **Succeeded** and **Failed** after further processing by Stripe, demonstrating how Repose provides clear feedback throughout the refund process.

**Refund Status Evidence:**

| Refund Processing Message | Refund Processing / Success | Refund Success / Failed |
|:---:|:---:|:---:|
| <a href="documentation/testing/refund-process-message.png"><img src="documentation/testing/refund-process-message.png" alt="Booking cancelled page showing a Refund Processing message" width="250"></a> | <a href="documentation/testing/refund-account-process.png"><img src="documentation/testing/refund-account-process.png" alt="My Account displaying one refund being processed and another successfully completed" width="250"></a> | <a href="documentation/testing/refund-account-failed.png"><img src="documentation/testing/refund-account-failed.png" alt="My Account displaying updated refund statuses, including a failed refund" width="250"></a> |

---

## Responsive Design Testing

Repose was developed using a mobile-first approach and tested using Chrome Developer Tools / Inspector at multiple viewport widths.

Testing focused on navigation, image scaling, service cards, forms, buttons, layout adaptation and ensuring that no unwanted horizontal scrolling occurs.

| Width | Device Category | Expected Behaviour | Actual Result | Status |
|---:|---|---|---|---|
| 320px | Small mobile | Content fits without unwanted horizontal scrolling | Worked as expected | Pass |
| 375px | Mobile | Hamburger navigation, cards and forms remain usable | Worked as expected | Pass |
| 768px | Tablet | Cards, typography and spacing adapt correctly | Worked as expected | Pass |
| 1024px | Tablet / small desktop | Navigation and grid layouts remain usable | Worked as expected | Pass |
| 1440px | Desktop | Full navigation and content remain centred and readable | Worked as expected | Pass |

All viewport sizes listed above were tested using Chrome Developer Tools. Responsive behaviour was verified during development and checked again during final testing.


**Test Evidence:**

| Mobile – 375px | Tablet – 768px | Desktop – 1440px |
|:---:|:---:|:---:|
| <a href="documentation/testing/responsive-mobile.png"><img src="documentation/testing/responsive-mobile.png" alt="Repose homepage at 375px mobile viewport" width="200"></a> | <a href="documentation/testing/responsive-tablet.png"><img src="documentation/testing/responsive-tablet.png" alt="Repose homepage at 768px tablet viewport" width="250"></a> | <a href="documentation/testing/responsive-desktop.png"><img src="documentation/testing/responsive-desktop.png" alt="Repose homepage at 1440px desktop viewport" width="350"></a> |

---


## Browser Compatibility

Repose was manually tested in Google Chrome and Safari on macOS to verify consistent functionality, appearance and responsiveness across both browsers.

The following features were tested in both browsers:

- Navigation and hamburger menu behaviour.
- Images and hero sections.
- Forms and date inputs.
- Booking flow.
- Stripe Checkout redirects.
- Login and registration.
- My Account functionality.
- Responsive layouts.

| Browser | Device / Operating System | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Google Chrome | macOS | All tested features display and function correctly | Worked as expected | Pass |
| Safari | macOS | All tested features display and function correctly | Worked as expected | Pass |

All listed browser compatibility checks were completed successfully. No browser-specific issues were identified during final testing.


---

## Accessibility Testing

Accessibility was considered throughout development and reviewed as part of Lighthouse testing. The following table also identifies additional manual checks.

| Test | Expected Result | Status |
|---|---|---|
| Semantic HTML | Appropriate structural elements and headings are used | Pass |
| Keyboard navigation | Interactive controls can be reached using Tab | Pass |
| Visible focus | Focus state is clearly visible on interactive controls | Pass |
| Form labels | Form inputs have appropriate labels | Pass |
| Navigation toggle | Hamburger has accessible label and state information | Pass |
| `aria-expanded` | State changes when mobile navigation opens/closes | Pass |
| `aria-controls` | Toggle references the mobile navigation element correctly | Pass |
| Image alternatives | Meaningful images include appropriate `alt` text | Pass |
| Decorative images | Decorative assets do not receive unnecessary descriptive text | Pass |
| Colour contrast | Text and controls remain readable against backgrounds | Pass |
| Zoom | Page remains usable at increased browser zoom | Pass |
| Reduced motion | Hero animation respects `prefers-reduced-motion` | Pass |
| Custom 404 | Error page provides a clear route back to the website | Pass |

---

## Code Validation


### HTML Validation

HTML validation was performed using the [W3C Nu HTML Checker](https://validator.w3.org/nu/). Identified structural warnings were addressed and the affected pages were revalidated.

Public pages were checked using their deployed URLs. Selected pages requiring authentication or an active booking session were validated by submitting their rendered HTML through the validator's text input option.

| Page | Result | Validation |
|---|---|---|
| Home | Pass | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2F) |
| About | Pass | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fabout%2F) |
| Treatments | Pass | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Ftreatments%2F) |
| Packages | Pass | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fpackages%2F) |
| Membership | Pass | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fmembership%2F) |
| Booking | Pass | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fbook%2F) |
| Booking Details | Pass (URL check) | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fbook%2Fdetails%2F) |
| Guest Details | Pass (URL check) | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fbook%2Fguest%2F) |
| Booking Review | Pass (URL check) | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fbook%2Freview%2F) |
| Registration | Pass | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fregister%2F) |
| Login | Pass | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Flogin%2F) |
| My Account | Pass (URL check) | [W3C Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Faccount%2F) |
| Payment Confirmation | Pass (rendered HTML) | [W3C Validator – Text Input](https://validator.w3.org/nu/#textarea) |
| Booking Rescheduling | Pass (rendered HTML) | [W3C Validator – Text Input](https://validator.w3.org/nu/#textarea) |
| Booking Cancellation | Pass (rendered HTML) | [W3C Validator – Text Input](https://validator.w3.org/nu/#textarea) |
| Cancellation Success | Pass (rendered HTML) | [W3C Validator – Text Input](https://validator.w3.org/nu/#textarea) |
| Custom 404 | Pass (rendered HTML) | [W3C Validator – Text Input](https://validator.w3.org/nu/#textarea) |

**Note:** Pages validated through text input were checked using the HTML generated by Django rather than the original template files. The custom 404 page was also checked this way because it correctly returns HTTP 404. Text input links open the validator rather than a saved result. URL checks on session-dependent or authenticated routes may validate a redirected page instead of the intended content.


### CSS Validation

The deployed pages were tested using the [W3C CSS Validation Service](https://jigsaw.w3.org/css-validator/).

All tested pages passed CSS validation successfully.

| Page | Result | Validation |
|---|---|---|
| Home | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| About | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fabout%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| Treatments | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Ftreatments%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| Packages | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fpackages%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| Membership | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fmembership%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| My Account | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Faccount%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| Book | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fbook%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| Booking Details | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fbook%2Fdetails%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| Guest Details | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fbook%2Fguest%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| Booking Review | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fbook%2Freview%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| Login | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Flogin%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| Register | Pass | [View result](https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Frepose-cff44b1bb103.herokuapp.com%2Fregister%2F&profile=css3svg&usermedium=all&warning=1&vextwarning=&lang=sv) |
| Booking Rescheduling | Pass (direct input) | [View result](https://jigsaw.w3.org/css-validator/validator) |
| Booking Cancellation | Pass (direct input) | [View result](https://jigsaw.w3.org/css-validator/validator) |
| Cancellation Success | Pass (direct input) | [View result](https://jigsaw.w3.org/css-validator/validator) |



The complete stylesheet was also validated directly using the W3C CSS Validation Service, with no errors reported.

### JavaScript Validation

JavaScript files were validated using [JSHint](https://jshint.com/) with ES6 enabled.

| File / Functionality | Result |
|---|---|
| Hamburger navigation | Pass – No warnings with ES6 enabled in JSHint. |
| Booking form interaction | Pass – No warnings with ES6 enabled in JSHint. |

### Python Validation

Python files were manually validated using the Code Institute Python Linter to check compliance with PEP 8 standards.
Any identified issues, including line length and indentation errors, were corrected and the affected files were revalidated.

| Application | Files Validated | Result |
|---|---|---|
| bookings | admin.py, apps.py, forms.py, models.py, payments.py, tests.py, views.py | Pass |
| config | settings.py, urls.py, wsgi.py | Pass |
| repose | apps.py, forms.py, urls.py, views.py, webhooks.py | Pass |
| memberships | admin.py, apps.py, models.py, payments.py, tests.py, views.py | Pass |
| services | admin.py, apps.py, models.py, views.py | Pass |

All 25 validated Python files passed the Code Institute Python Linter checks after corrections.

#### Python Validation Evidence

The following screenshots provide examples of successful PEP 8 validation using the Code Institute Python Linter. Click on an image to view it in full size.

| File | Validation Screenshot |
|---|---|
| `repose/forms.py` | <a href="documentation/testing/linter-repose-forms.png"><img src="documentation/testing/linter-repose-forms.png" alt="Repose forms Python validation" width="180"></a> |
| `repose/webhooks.py` | <a href="documentation/testing/linter-repose-webooks.png"><img src="documentation/testing/linter-repose-webooks.png" alt="Webhooks Python validation" width="180"></a> |
| `memberships/tests.py` | <a href="documentation/testing/linter-membership-test.png"><img src="documentation/testing/linter-membership-test.png" alt="Membership tests Python validation" width="180"></a> |
| `memberships/payments.py` | <a href="documentation/testing/linter-membership-payments.png"><img src="documentation/testing/linter-membership-payments.png" alt="Membership payments Python validation" width="180"></a> |
| `bookings/forms.py` | <a href="documentation/testing/linter-booking-forms.png"><img src="documentation/testing/linter-booking-forms.png" alt="Booking forms Python validation" width="180"></a> |
| `bookings/tests.py` | <a href="documentation/testing/linter-booking-test.png"><img src="documentation/testing/linter-booking-test.png" alt="Booking tests Python validation" width="180"></a> |


#### Additional Validation with Flake8

In addition to the manual validation performed using the Code Institute
Python Linter, the project was checked using Flake8 to ensure consistent
PEP 8 compliance across the Python codebase.

The following command was executed from the project's root directory:

```bash
python -m flake8 . --max-line-length=79 --exclude=.git,.venv,venv,env,__pycache__,migrations
```

**Result: Pass**

Flake8 completed without reporting any errors or warnings. This confirms
that all included Python files passed the configured linting checks.

Django-generated migration files and virtual environment directories
were excluded from this validation.

---

## Lighthouse Testing

Lighthouse was used to evaluate the performance, accessibility, best practices and SEO of the deployed application.


| Page | Performance | Accessibility | Best Practices | SEO | Test Evidence |
|---|---:|---:|---:|---:|---|
| Home | 78 | 100 | 100 | 91 | <a href="documentation/testing/lighthouse-home.png"><img src="documentation/testing/lighthouse-home.png" alt="Lighthouse results for the Home page" width="200"></a> |
| About | 99 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-about.png"><img src="documentation/testing/lighthouse-about.png" alt="Lighthouse results for the About page" width="200"></a> |
| Treatments | 88 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-treatments.png"><img src="documentation/testing/lighthouse-treatments.png" alt="Lighthouse results for the Treatments page" width="200"></a> |
| Packages | 82 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-packages.png"><img src="documentation/testing/lighthouse-packages.png" alt="Lighthouse results for the Packages page" width="200"></a> |
| Login | 99 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-login.png"><img src="documentation/testing/lighthouse-login.png" alt="Lighthouse results for the Login page" width="200"></a> |
| Registration | 99 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-register.png"><img src="documentation/testing/lighthouse-register.png" alt="Lighthouse results for the Registration page" width="200"></a> |
| My Account | 99 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-account.png"><img src="documentation/testing/lighthouse-account.png" alt="Lighthouse results for the My Account page" width="200"></a> |
| Booking | 98 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-book.png"><img src="documentation/testing/lighthouse-book.png" alt="Lighthouse results for the Booking page" width="200"></a> |
| Booking Details | 99 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-book-details.png"><img src="documentation/testing/lighthouse-book-details.png" alt="Lighthouse results for Booking Details" width="200"></a> |
| Guest Details | 100 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-book-guest.png"><img src="documentation/testing/lighthouse-book-guest.png" alt="Lighthouse results for Guest Details" width="200"></a> |
| Booking Review | 99 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-book-review.png"><img src="documentation/testing/lighthouse-book-review.png" alt="Lighthouse results for Booking Review" width="200"></a> |
| Payment Confirmation | 99 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-book-success.png"><img src="documentation/testing/lighthouse-book-success.png" alt="Lighthouse results for the Payment Confirmation page" width="200"></a> |
| Booking Rescheduling | 100 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-reschedule.png"><img src="documentation/testing/lighthouse-reschedule.png" alt="Lighthouse results for the Booking Rescheduling page" width="200"></a> |
| Booking Cancellation | 99 | 100 | 100 | 100 | <a href="documentation/testing/lighthouse-cancel.png"><img src="documentation/testing/lighthouse-cancel.png" alt="Lighthouse results for the Booking Cancellation page" width="200"></a> |


### Test Observations

- Lighthouse performance scores varied between test runs, particularly on image-heavy pages. Results were sometimes higher in Incognito mode or alternative browsers, indicating that browser and system conditions may influence performance.
- Pages with fewer large images generally achieved higher performance scores.
- Image loading was improved using lazy loading for below-the-fold images and prioritised loading for hero images. Further optimisation, including WebP conversion, remains a potential future improvement.

---

## Deployment Testing

The deployed Heroku version was tested separately from the local development environment.

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Open deployed Home page | Website loads successfully | Worked as expected | Pass |
| Static CSS | Styles load with `DEBUG=False` | Worked as expected | Pass |
| Static images | Images load correctly | Worked as expected | Pass |
| Custom 404 | Invalid URL displays styled custom error page | Worked as expected | Pass |
| PostgreSQL data | Treatments and packages load from production database | Worked as expected | Pass |
| Django Admin | Admin dashboard and model lists load successfully | Worked as expected after runtime fix | Pass |
| Registration/Login | Authentication works in production | Worked as expected | Pass |
| Booking flow | Booking can be completed on deployed site | Worked as expected | Pass |
| Stripe Checkout | Deployed site redirects to Stripe test Checkout | Worked as expected | Pass |
| Stripe webhook | Production webhook receives and processes successful payment | Worked as expected | Pass |
| Membership purchase | Membership can be purchased in Stripe test mode | Worked as expected | Pass |
| My Account | Paid booking and membership information display correctly | Worked as expected | Pass |

### Deployment Issue Resolved During Testing

During initial deployment, Heroku selected Python 3.14.8. The application itself loaded, but some Django Admin model-list pages returned a server error.

A `.python-version` file was added to the project root specifying Python 3.12. After redeployment, the Django Admin interface worked correctly.

---

## Automated Testing

Automated tests were implemented using Django's built-in testing framework to verify core application functionality, form validation, user permissions, membership restrictions, booking management, and Stripe payment and refund handling.

The application includes **53 automated tests**, organised into ten test classes across the `bookings`, `memberships`, and `repose` apps.

Django's `TestCase` and test client were used to simulate user interactions and verify database changes. Stripe API responses and webhook events were mocked where appropriate, allowing payment-related functionality to be tested without processing real transactions.

### Test Coverage Overview

| Test Class | Tests | Result |
|---|---:|---|
| `BookingCancellationTests` | 8 | Pass |
| `BookingRescheduleTests` | 6 | Pass |
| `BookingCreationValidationTests` | 4 | Pass |
| `BookingCreationTests` | 8 | Pass |
| `BookingPaymentTests` | 11 | Pass |
| `MembershipSecurityTests` | 3 | Pass |
| `MembershipDiscountTests` | 2 | Pass |
| `MembershipCheckoutTests` | 7 | Pass |
| `RegistrationTests` | 2 | Pass |
| `LoginTests` | 2 | Pass |
| **Total** | **53** | **Pass** |

### Booking Creation and Validation Tests

These tests verify that booking forms validate user input correctly, that bookings are created with the appropriate initial payment status, and that authenticated users cannot reuse another user's pending booking.

Additional tests verify that Stripe Checkout sessions are recorded correctly, changed booking details result in a new pending booking, and previous Checkout sessions are handled safely before initiating another payment.


| Test | Description | Result |
|---|---|---|
| Valid booking details | Verifies that valid booking details are accepted. | Pass |
| Invalid booking time | Verifies that booking times outside the permitted time slots are rejected. | Pass |
| Past date validation | Verifies that users cannot create bookings for dates in the past. | Pass |
| Maximum guest limit | Verifies that bookings exceeding the permitted number of guests are rejected. | Pass |
| Successful booking creation | Verifies that a booking is created with the correct details and `pending` payment status, and that its Stripe Checkout session, expected amount, and currency are recorded. | Pass |
| Pending booking ownership | Verifies that an authenticated user cannot reuse another user's pending booking through a manipulated session reference. | Pass |
| Changed booking details | Verifies that changing booking details creates a new pending booking instead of incorrectly reusing an existing one. | Pass |
| Previous open Checkout session | Verifies that a previous open Stripe Checkout session is expired before a new Checkout session is created. | Pass |
| Completed Checkout session | Verifies that a completed Checkout session prevents the creation of another payment session for the same pending booking. | Pass |
| Stripe API failure | Verifies that a Stripe API error prevents another Checkout session from being created when a previous session cannot be verified. | Pass |
| Unknown Checkout status | Verifies that an unexpected Stripe Checkout status blocks further payment processing. | Pass |
| Stripe Checkout API failure | Verifies that a Stripe error during Checkout creation redirects the user safely, keeps the booking pending, and does not create a Checkout record. | Pass |

**Test classes:** `BookingCreationValidationTests` and `BookingCreationTests`

**Test Results:**

<p align="center">
<img src="documentation/testing/testing-booking-result.png" alt="Booking validation test results" width="400">
</p>

<p align="center">
<img src="documentation/testing/testing-booking-creation-result.png" alt="Booking creation test results" width="400">
</p>

### Booking Rescheduling Tests

These tests verify that users can reschedule eligible bookings while enforcing ownership restrictions and validating the selected date and time.

| Test | Description | Result |
|---|---|---|
| Successful rescheduling | Verifies that users can reschedule their own bookings and that the updated date and time are saved correctly. | Pass |
| Booking ownership | Verifies that users cannot reschedule another user's booking, even by accessing the URL directly. | Pass |
| Past date validation | Verifies that bookings cannot be rescheduled to a date in the past. | Pass |
| Invalid time validation | Verifies that booking times outside the permitted time slots are rejected. | Pass |
| Past booking restriction | Verifies that bookings which have already taken place cannot be rescheduled. | Pass |
| Login required | Verifies that unauthenticated users are redirected to the login page when attempting to access rescheduling. | Pass |

**Test class:** `BookingRescheduleTests`

**Test Results:**

<p align="center">
<img src="documentation/testing/testing-reschedule-result.png" alt="Booking rescheduling test results" width="400">
</p>

### Booking Cancellation and Refund Tests

These tests verify booking cancellation functionality, user permissions, Stripe refund handling, and webhook updates. They also check that failed refund requests do not prevent bookings from being cancelled.

| Test | Description | Result |
|---|---|---|
| Cancel without Stripe ID | Verifies that a user can cancel their booking without a Stripe PaymentIntent ID. | Pass |
| Booking ownership | Verifies that users cannot cancel another user's booking. | Pass |
| Stripe API failure | Confirms that a Stripe error does not prevent booking cancellation. | Pass |
| Successful refund | Verifies that a successful refund is recorded correctly. | Pass |
| Pending refund | Verifies that pending refunds are recorded while the booking is cancelled. | Pass |
| Requires Action refund | Verifies that a refund requiring further action is recorded correctly while the booking is cancelled. | Pass |
| Refund webhook | Verifies that the webhook updates the correct cancellation record. | Pass |
| Duplicate cancellation | Verifies that repeated cancellation requests do not trigger duplicate refunds. | Pass |

**Test class:** `BookingCancellationTests`

**Test Results:**

<p align="center">
<img src="documentation/testing/testing-cancel-result.png" alt="Booking cancellation test results" width="400">
</p>


### Stripe Payment Tests

These tests verify that bookings are only marked as paid after a successful Stripe payment has been verified against the stored Checkout session.

The tests cover payment status, Checkout session identification, expected amount, currency, PaymentIntent references, webhook processing, duplicate payment confirmations, and protection against reactivating cancelled bookings.

| Test | Description | Result |
|---|---|---|
| Unpaid checkout | Verifies that an unpaid Checkout session does not confirm the booking or change its payment status. | Pass |
| Successful payment | Verifies that a valid paid Checkout session updates the booking status to `paid` and stores the Stripe PaymentIntent ID. | Pass |
| Missing session ID | Verifies that accessing the payment success page without a Checkout session ID redirects the user without confirming payment. | Pass |
| Invalid Checkout session | Verifies that an invalid Stripe Checkout session is rejected without changing the booking's payment status. | Pass |
| Payment webhook | Verifies that a simulated successful Stripe webhook confirms the correct booking and saves the PaymentIntent ID. | Pass |
| Cancelled booking protection | Verifies that a paid Checkout session cannot reactivate a previously cancelled booking. | Pass |
| Cancelled booking webhook protection | Verifies that a Stripe webhook cannot reactivate a previously cancelled booking. | Pass |
| Incorrect payment amount | Verifies that a Checkout session with an amount different from the expected booking total is rejected. | Pass |
| Incorrect currency | Verifies that a Checkout session using an unexpected currency is rejected. | Pass |
| Unknown Checkout session | Verifies that a Checkout session not registered in the database cannot confirm a booking. | Pass |
| Duplicate payment confirmation | Verifies that repeated confirmation of the same payment does not process the booking again or update its original processing timestamp. | Pass |

**Test class:** `BookingPaymentTests`

**Test Results:**

<p align="center">
<img src="documentation/testing/testing-payment-result.png" alt="Booking payment test results" width="400">
</p>

### Membership Security Tests

These tests verify that membership-related booking restrictions are enforced and that expired memberships no longer provide active membership benefits.

| Test | Description | Result |
|---|---|---|
| Active membership and Spa Access | Verifies that an active member cannot book Spa Access separately because it is already included in their membership. | Pass |
| Expired membership | Verifies that a user with an expired membership can book Spa Access as a regular customer. | Pass |
| Multiple guests | Verifies that an active member cannot book a membership treatment for multiple guests. | Pass |

**Test class:** `MembershipSecurityTests`

**Test Results:**

<p align="center">
<img src="documentation/testing/testing-membership-result.png" alt="Membership security test results" width="400">
</p>

### Membership Discount Tests

These tests verify that the membership discount is calculated correctly and that users cannot access another user's membership benefits by manipulating request parameters.

| Test | Description | Result |
|---|---|---|
| Active membership discount | Verifies that an active member receives a 15% treatment discount and that the discounted amount is sent correctly to Stripe Checkout. | Pass |
| Membership ownership | Verifies that a non-member cannot obtain another user's discount by submitting manipulated membership or user IDs. | Pass |

**Test class:** `MembershipDiscountTests`

**Test Results:**

<p align="center">
<img src="documentation/testing/testing-membership-2-result.png" alt="Membership discount test results" width="400">
</p>

### Membership Checkout Tests

These tests verify that Stripe Checkout sessions for annual memberships are recorded correctly and that membership activation only occurs after the payment has been verified.

The tests cover the expected payment amount, currency, user ownership, successful membership activation, and protection against duplicate payment processing.

| Test | Description | Result |
|---|---|---|
| Membership Checkout creation | Verifies that a membership Checkout session is created with the correct user, expected payment amount, currency, and Stripe session ID. | Pass |
| Successful membership payment | Verifies that a valid paid Checkout session activates the correct membership and records the payment processing timestamp. | Pass |
| Duplicate membership payment | Verifies that repeated confirmation of the same payment does not activate or update the membership again. | Pass |
| Incorrect payment amount | Verifies that a membership payment with an incorrect amount is rejected without activating the membership. | Pass |
| Incorrect currency | Verifies that a membership payment using an unexpected currency is rejected. | Pass |
| Incorrect user | Verifies that a Checkout session containing a user ID that does not match the stored Checkout record cannot activate a membership. | Pass |
| Stripe Checkout API failure | Verifies that a Stripe error during Checkout creation redirects the user safely without creating a Checkout record or activating a membership. | Pass |

**Test class:** `MembershipCheckoutTests`

**Test Results:**

<p align="center">
<img src="documentation/testing/testing-membership-checkout-result.png" alt="Membership Checkout test results" width="400">
</p>

### User Registration Tests

These tests verify successful account registration and validation of duplicate email addresses.

| Test | Description | Result |
|---|---|---|
| Successful registration | Verifies that a new user account is created, the user is automatically authenticated, and they are redirected to their account page. | Pass |
| Duplicate email validation | Verifies that an email address already registered to another account is rejected, regardless of letter case. | Pass |

**Test class:** `RegistrationTests`

**Test Results:**

<p align="center">
<img src="documentation/testing/testing-reg-result.png" alt="Registration test results" width="400">
</p>

### User Login Tests

These tests verify that registered users can authenticate successfully and that invalid login credentials do not create an authenticated session.

| Test | Description | Result |
|---|---|---|
| Successful login | Verifies that a registered user can log in with valid credentials and that an authenticated session is created. | Pass |
| Invalid login | Verifies that an incorrect password is rejected and that the user remains unauthenticated. | Pass |

**Test class:** `LoginTests`

**Test Results:**

<p align="center">
<img src="documentation/testing/testing-login-result.png" alt="Login test results" width="400">
</p>

### Running the Tests

All automated tests can be executed from the project root using:

```bash
python manage.py test
```

Individual test classes can also be executed separately. For example:

```bash
python manage.py test bookings.tests.BookingCancellationTests
```

Django automatically creates a separate test database, executes the selected tests, and removes the test database once testing is complete.

### Test Results

All 53 automated tests have passed when executed together using Django's test runner.

The test suite covers form validation, user authentication and permissions, booking CRUD functionality, membership restrictions and discounts, Stripe Checkout verification, payment processing, refund handling, and protection against duplicate or invalid payment confirmations.

**Full Test Suite Results:**

<p align="center">
<img src="documentation/testing/testing-all-result.png" alt="All automated test results" width="400">
</p>


### Stripe Testing

Stripe API calls and webhook events were mocked during automated testing to verify application behaviour under controlled conditions.

These automated tests do not independently verify Stripe's webhook signature validation or the complete live payment process.

The payment, cancellation, and refund workflows were therefore also tested separately using **Stripe Sandbox**, including successful payments, successful refunds, pending refunds, failed refunds, and webhook processing.

The results of these end-to-end checks are documented in the relevant manual testing sections.

---
