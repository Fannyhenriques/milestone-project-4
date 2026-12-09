# Repose Spa & Wellness

<p align="center">
  <img
    src="documentation/images/features/responsive-repose.png"
    alt="Responsive preview of the Repose Spa & Wellness website across multiple screen sizes"
    width="700"
  >
</p>

Repose Spa & Wellness is a full-stack Django booking and membership platform created for a fictional London spa and wellness business.

Visitors can explore treatments, spa packages and membership benefits, while the booking flow allows customers to reserve spa access, treatments or packages and complete payment securely through Stripe Checkout. Registered users can view, reschedule and cancel their upcoming bookings, access their booking history, track cancellations and refund statuses, and view their membership information through their personal account area. Active members also receive additional benefits such as complimentary spa access and discounted standalone treatments.

The project was designed around a calm, minimal user experience that reflects the Repose brand while keeping the booking and payment process clear and easy to follow across mobile, tablet and desktop devices.

## Live Site

- [View the live Repose Spa & Wellness website](https://repose-cff44b1bb103.herokuapp.com/)

---

## Table of Contents

- [User Experience](#user-experience)
- [Wireframes](#wireframes)
- [Application Features](#application-features)
  - [Reschedule Booking](#reschedule-booking)
  - [Cancel Booking](#cancel-booking)
- [Booking & Membership Development](#booking--membership-development)
  - [Booking Management & Refund Architecture](#booking-management--refund-architecture)
- [Design & Accessibility](#design--accessibility)
- [User Stories](#user-stories)
- [Future Features & Improvements](#future-features--improvements)
- [Entity Relationship Diagram](#entity-relationship-diagram)
- [Data Model](#data-model)
- [Technologies Used](#technologies-used)
- [Testing](#testing)
- [Bugs](#bugs)
- [Deployment](#deployment)
- [Credits](#credits)


---

# User Experience

## Strategy

### Purpose

The purpose of Repose Spa & Wellness is to provide a clear and accessible platform where customers can explore spa services, make bookings and purchase annual memberships online.

The application combines booking management, secure payments and personal account features, allowing registered users to view, reschedule and cancel their bookings while keeping track of their booking history, cancellations and refund statuses. The platform also allows the business to manage treatments, packages, bookings and memberships through Django Admin.

### User Needs

Users should be able to:

- Quickly understand what Repose Spa & Wellness offers.
- Explore the Home, About, Treatments, Packages and Membership pages without creating an account.
- Compare treatments and packages using clear descriptions and prices, with duration information provided for treatments.
- Understand membership benefits and pricing before purchasing.
- Book spa access, treatments or packages through a simple, structured booking flow.
- Select valid booking dates, times and guest quantities.
- Review booking details and the total price before payment.
- Complete payments securely through Stripe Checkout.
- Register and log in to access personalised account features.
- View upcoming and previous confirmed bookings through My Account.
- Reschedule eligible upcoming bookings by selecting a new date and time.
- Cancel eligible upcoming bookings through a confirmation process.
- View cancelled bookings and track refund statuses through My Account.
- Purchase an annual membership and view its status and validity dates.
- Receive eligible membership discounts on standalone treatments.
- Log out securely.
- Use the website comfortably across mobile, tablet and desktop devices.

### Site Owner Goals

The site owner should be able to:

- Present treatments and spa packages clearly to potential customers.
- Accept online bookings for spa access, treatments and packages.
- Sell annual memberships through the website.
- Perform CRUD operations on treatments, packages and other relevant records through Django Admin.
- Update service information through the database rather than editing page templates.
- Keep booking and payment records organised.
- Reliably distinguish between pending and completed payments, and track booking cancellations and refund statuses.
- Apply membership-specific benefits and booking rules consistently.


## UX Design Approach

Repose Spa & Wellness uses a minimal and uncluttered interface. The visual design is intended to reflect the calm and relaxing experience associated with the Repose brand rather than overwhelm users with unnecessary visual elements.

The layout focuses on clear navigation, generous spacing, restrained colours and clearly defined calls to action. The purpose of this is to make it easy for visitors to locate treatments, packages, membership information and the booking process without unnecessary distractions.

The booking journey follows the same principle by dividing the process into individual steps rather than presenting one large form. Users first choose what they would like to book, then select booking details, enter guest information, review the booking and finally continue to Stripe Checkout.

---

## Wireframes

- The wireframes were created to establish the basic layout and structure of Repose Spa & Wellness before development.
    Separate mobile, tablet and desktop layouts illustrate how the interface adapts to different screen sizes.

<table>
  <tr>
    <th>Mobile</th>
    <th>Tablet</th>
    <th>Desktop</th>
  </tr>
  <tr>
    <td><img src="documentation/images/responsive/wireframe-mobile.png" alt="Initial Repose mobile wireframe" width="200"></td>
    <td><img src="documentation/images/responsive/wireframe-tablet.png" alt="Initial Repose tablet wireframe" width="300"></td>
    <td><img src="documentation/images/responsive/wireframe-desktop.png" alt="Initial Repose desktop wireframe" width="400"></td>
  </tr>
</table>


---

# Application Features

## Core Features

Repose includes:

- Full CRUD functionality for administrative data management, allowing authorised administrators to create, read, update and delete treatments, packages, bookings, memberships and other relevant records through Django Admin.
- Public pages for About, Treatments, Packages and Membership information.
- Database-driven treatment and package content.
- User registration, login and logout.
- Responsive mobile-first navigation with an animated hamburger menu.
- Multi-step booking for spa access, treatments and packages.
- Date, time and guest selection with backend validation.
- Stripe Checkout for booking and membership payments.
- Stripe webhooks for payment confirmation and refund status updates.
- Personal account page showing upcoming bookings, previous bookings, cancellations, refund statuses and membership information.
- Customer-facing booking management, allowing authenticated users to reschedule and cancel their own eligible upcoming bookings.
- Booking cancellation with confirmation, Stripe refund processing and retained cancellation history.
- Annual membership purchase linked directly to the authenticated user.
- Automatic member treatment discount rules.
- Custom 404 page for invalid URLs.

## Site Pages

### Home Page

The Home page introduces the Repose brand through a large hero image and introductory content. Four fully clickable image cards provide access to About Us, Treatments, Packages and Membership, with subtle hover effects to improve visual feedback and navigation.

<p align="center">
  <img
    src="documentation/images/features/homepage.png"
    alt="Repose Spa & Wellness homepage"
    width="500"
  >
</p>

<p align="center">
  <img
    src="documentation/images/features/homepage-cards.png"
    alt="Repose homepage feature cards linking to the main site sections"
    width="500"
  >
</p>

On larger screens, navigation links are displayed horizontally to provide a clear and accessible layout. On smaller screens, the navigation collapses into a hamburger menu to prevent overcrowding and maintain a clean, user-friendly design.

The navigation also adapts based on the user's authentication status. Visitors who are not logged in can access the Login and Register pages, while authenticated users are presented with a My Account option instead.


<table>
  <tr>
    <th>Desktop - Logged In</th>
    <th>Desktop - Logged Out</th>
    <th>Mobile Navigation</th>
  </tr>
  <tr>
    <td>
      <img
        src="documentation/images/features/navbar-desktop-loggedin.png"
        alt="Repose desktop navigation for logged-in users"
        width="300"
      >
    </td>
    <td>
      <img
        src="documentation/images/features/navbar-desktop-loggedout.png"
        alt="Repose desktop navigation for logged-out users"
        width="300"
      >
    </td>
    <td>
      <img
        src="documentation/images/features/navbar-mobile.png"
        alt="Repose mobile navigation with hamburger menu"
        width="300"
      >
    </td>
  </tr>
</table>


### About Page

The About page introduces Repose Spa & Wellness and provides visitors with information about the spa and its facilities.

<p align="center">
  <img
    src="documentation/images/features/about-page.png"
    alt="Repose Spa & Wellness About page"
    width="500"
  >
</p>

### Treatments Page

The Treatments page displays active treatments retrieved from the database, organised into three categories: Massage, Body Treatments and Facials.

Each treatment card displays the treatment name, description, duration and price. Clicking on a treatment card takes the user to the booking page, where they can select their booking type and preferred treatment.

<p align="center">
  <img
    src="documentation/images/features/treatment-page.png"
    alt="Repose treatments page showing treatment cards"
    width="500"
  >
</p>

- Repose members receive a 15% discount on standalone treatments. The discount is automatically applied during the booking process, ensuring that members receive the correct price.

### Packages Page

The Packages page displays spa packages retrieved from the database. Each package card presents a description, included services and price.

<p align="center">
  <img
    src="documentation/images/features/packages-page.png"
    alt="Repose packages page showing available spa packages"
    width="500"
  >
</p>

- Package inclusions are stored as multi-line text and displayed as a list, allowing the content to be updated through Django Admin without modifying the template.

### Membership Page

The Membership page explains the annual Repose membership and its benefits.

Membership benefits include:

- Complimentary spa access Monday-Sunday, 09:00-21:00.
- Access to fitness facilities Monday-Sunday.
- Complimentary yoga classes.
- 15% off standalone treatments.
- Exclusive member offers.

<p align="center">
  <img
    src="documentation/images/features/membership-page.png"
    alt="Repose annual membership page"
    width="500"
  >
</p>

The annual membership costs £999 and is paid in a single payment through Stripe Checkout.

Visitors who wish to purchase a membership must first create an account. If they are not registered, they are redirected to the registration page and then returned to the membership process to complete their purchase.

For active members, the purchase button is replaced with a link to their membership information under My Account.

### Booking Step One

The first booking step allows the user to choose between:

- Spa Access
- Treatment
- Package

When Treatment or Package is selected, JavaScript displays the corresponding service field while hiding the irrelevant field.
The available booking options depend on the user's membership status. For authenticated users with an active membership, the Spa Access option is removed, as complimentary spa access is already included in their membership. These users can still book treatments and packages, with a 15% discount applied to eligible standalone treatments.

<p align="center">
  <img
    src="documentation/images/features/booking-step-one.png"
    alt="First step of the Repose booking form"
    width="500"
  >
</p>

After successful validation, the booking type and related treatment or package ID are stored temporarily in the session and the user continues to the booking details step.

### Booking Details

The Booking Details page collects the booking date, time and guest quantity.

Available times depend on the selected booking type and service. Backend validation prevents users from selecting past dates or invalid same-day times.

<p align="center">
  <img
    src="documentation/images/features/booking-details.png"
    alt="Repose booking details form with date time and guest selection"
    width="500"
  >
</p>

The date field is enhanced so the date picker can be opened by clicking the field rather than only the browser calendar icon.

### Guest Details

Guest details are collected before the final review stage. For logged-in users, the form is automatically pre-filled with their account details, while guest users must enter their information manually.

<p align="center">
  <img
    src="documentation/images/features/guest-details.png"
    alt="Repose guest details form"
    width="500"
  >
</p>

### Booking Review

The Booking Review page provides a final summary before payment, including the selected service, date, time, guest quantity and total price.

<p align="center">
  <img
    src="documentation/images/features/booking-review.png"
    alt="Repose booking review page before Stripe payment"
    width="500"
  >
</p>

For active members booking a standalone treatment, the 15% member discount is reflected in the review price. Packages remain at full price.

The user can cancel and return to the website or continue to Stripe Checkout.

### Stripe Checkout

Stripe Checkout is used for secure test-mode payments for both bookings and memberships.

<p align="center">
  <img
    src="documentation/images/features/stripe-checkout.png"
    alt="Stripe Checkout payment page for a Repose booking"
    width="500"
  >
</p>

Declined card payments are handled directly by Stripe's hosted checkout page, allowing the user to retry without leaving the payment flow.

### Payment Success and Checkout Cancellation

After successful payment, the user is returned to a confirmation page. The application also verifies the Stripe Checkout Session and updates the related booking or membership.

<p align="center">
  <img
    src="documentation/testing/stripe-success.png"
    alt="Repose payment success confirmation page"
    width="500"
  >
</p>

If the user cancels the Checkout flow, a cancellation page explains that the purchase was not completed.

<p align="center">
  <img
    src="documentation/testing/stripe-cancel.png"
    alt="Repose payment cancellation page"
    width="500"
  >
</p>

### Registration Page

Visitors can create an account through the Registration page. Registration is used for personalised account features and is required before purchasing a membership.

<p align="center">
  <img
    src="documentation/images/features/register-page.png"
    alt="Repose registration form"
    width="500"
  >
</p>

The registration form validates account details on the backend and prevents duplicate email addresses.

### Login Page

Existing users can log in using their username and password.

<p align="center">
  <img
    src="documentation/images/features/login-page.png"
    alt="Repose login form"
    width="500"
  >
</p>

### My Account Page

The My Account page is available to authenticated users and provides a personal overview of their bookings, cancellations, refund statuses and membership information.

Upcoming bookings, previous bookings and cancellations are displayed in separate sections using reusable card layouts. Each upcoming booking includes options to reschedule or cancel the reservation.

Upcoming Bookings only includes confirmed bookings with a future date or a start time that has not yet passed. Once the scheduled start time is reached, the booking is displayed under Previous Bookings instead.

Users can reschedule eligible upcoming bookings by selecting a new date and time, with backend validation ensuring that only valid booking slots can be selected. They can also cancel eligible bookings through a confirmation process, which initiates a refund request through Stripe. Cancelled bookings are removed from Upcoming Bookings and displayed in the Cancellations section, where users can track their refund status.

The Cancellations section provides clear visual feedback for refunds that are processing, successfully completed, failed or require further attention. These statuses are updated based on Stripe webhook events.

Reschedule and Cancel Booking buttons are only available for eligible upcoming bookings. This prevents users from attempting to modify bookings that have already started or taken place.


<p align="center">
  <img
    src="documentation/images/features/account-page.png"
    alt="Repose My Account page showing bookings and membership information"
    width="500"
  >
</p>

If the user has an active membership, the membership start and end dates are displayed. Otherwise, a call to action links to the Membership page.

<table>
  <tr>
    <th>Active Member</th>
    <th>Not a Member</th>
  </tr>
  <tr>
    <td>
      <img
        src="documentation/images/features/membership-status.png"
        alt="My Account showing an active membership and validity dates"
        width="500"
      >
    </td>
    <td>
      <img
        src="documentation/images/features/no-member-status.png"
        alt="My Account showing no active membership and a membership signup link"
        width="500"
      >
    </td>
  </tr>
</table>



### Reschedule Booking

Authenticated users can reschedule their own eligible upcoming bookings directly from My Account.
Each booking displayed under Upcoming Bookings has a **Reschedule** button. Clicking this button redirects the user to a dedicated rescheduling page for that specific booking. Users can only reschedule their own confirmed bookings that have not yet taken place.

The rescheduling page displays the existing booking date and time, along with the number of guests. The user can change the date, time or both, while the original service and guest quantity remain unchanged.

Available booking times depend on the selected service. Both frontend restrictions and Django backend validation ensure that users cannot select past dates, past times on the current day or time slots that are not valid for the booking type.

Users can either return to My Account without saving their changes or click **Confirm Reschedule** to update the booking.


<table>
  <tr>
    <th>Reschedule Booking</th>
    <th>Invalid Booking Time</th>
  </tr>
  <tr>
    <td>
      <img
        src="documentation/images/features/reschedule-page.png"
        alt="Reschedule Booking page showing date and time selection"
        width="500"
      >
    </td>
    <td>
      <img
        src="documentation/images/features/reschedule-error-message.png"
        alt="Validation error displayed when selecting an invalid booking time"
        width="500"
      >
    </td>
  </tr>
</table>


Once the changes have been successfully saved:

- The existing Booking record is updated with the new date and/or time.
- The user is redirected back to My Account.
- A Django success message is displayed at the top of the page, confirming that the booking has been rescheduled.
- The updated booking details are immediately visible under Upcoming Bookings.


<p align="center">
  <img
    src="documentation/images/features/rescheduled-success.png"
    alt="Reschedule Booking success message"
    width="500"
  >
</p>


### Cancel Booking

Authenticated users can cancel their own eligible upcoming bookings directly from My Account.

Each booking displayed under Upcoming Bookings has a **Cancel Booking** button. Clicking this button redirects the user to a dedicated cancellation confirmation page for that specific booking. Users can only cancel their own confirmed bookings that have not yet taken place.

The cancellation page displays a summary of the selected booking, including the service, date, time and number of guests. It also informs the user that cancelling the booking will initiate a refund request through Stripe to the original payment method.

The user can choose to:

- Click **Go Back** to return to My Account without cancelling.
- Click **Confirm Cancellation** to proceed with the cancellation.

For additional protection against accidental cancellations, clicking **Confirm Cancellation** opens a browser confirmation dialog asking the user to confirm their decision once more.

<table>
  <tr>
    <th>Cancellation Review</th>
    <th>Cancellation Confirmation Dialog</th>
  </tr>
  <tr>
    <td>
      <img
        src="documentation/images/features/cancel-page.png"
        alt="Cancel Booking page showing details for booking cancellation"
        width="500"
      >
    </td>
    <td>
      <img
        src="documentation/images/features/cancel-modal.png"
        alt="Confirmation dialog when clicking confirm cancellation"
        width="500"
      >
    </td>
  </tr>
</table>

If the user dismisses the confirmation dialog, the cancellation is not submitted and the booking remains unchanged.

If the user confirms the cancellation:

- The original Booking record is deleted from the database.
- A separate CancellationRecord is created to preserve the original booking details, cancellation history and relevant payment information.
- If the original Stripe payment reference is available, a refund request is submitted through Stripe. If the refund cannot be confirmed, its status is flagged for review.
- The user is redirected to a Booking Cancelled confirmation page.

The confirmation page displays the cancellation result and provides feedback about the refund. Depending on the response from Stripe, the page informs the user whether the refund has been initiated, is being processed or requires further attention.

A **View My Account** button allows the user to return to their account.

Once cancelled, the booking is removed from Upcoming Bookings and is instead represented by a record under the **Cancellations** section of My Account. Here, users can view the cancelled booking, original booking date and time, and the current refund status. Refund statuses are updated through Stripe webhook events, allowing users to follow the progress of their refund.

<table>
  <tr>
    <th>Cancellation Confirmation</th>
    <th>Cancellation & refund status</th>
  </tr>
  <tr>
    <td>
      <img
        src="documentation/images/features/cancelled-confirmation-message.png"
        alt="Cancellation Confirmation message"
        width="500"
      >
    </td>
    <td>
      <img
        src="documentation/images/features/cancellation-cards.png"
        alt="Cancellation & refund status shown in My account"
        width="500"
      >
    </td>
  </tr>
</table>

### Custom 404 Page

A custom 404 page is displayed when a user attempts to visit a route that does not exist. It uses the shared Repose layout and provides a clear link back to the Home page.

<p align="center">
  <img
    src="documentation/images/features/404-page.png"
    alt="Custom Repose 404 page with return to home button"
    width="500"
  >
</p>

### Django Admin

Django Admin provides authorised administrators with full CRUD functionality for the application's registered models, including treatments, packages, bookings, memberships and cancellation records.

Administrators can:

- **Create** new treatments, packages, bookings and membership records.
- **Read** and review existing bookings, memberships, cancellation records and related refund information.
- **Update** service details, prices, availability, bookings and memberships.
- **Delete** records that are no longer required.

This allows the site owner to manage the spa's services, bookings and memberships, while also reviewing cancellation history and refund statuses, without editing the application code directly.

<p align="center">
  <img
    src="documentation/images/features/django-admin.png"
    alt="Django Admin interface for Repose Spa & Wellness"
    width="500"
  >
</p>

---

# Booking & Membership Development

## Multi-Step Booking Approach

The booking feature was developed in stages to keep the project structure clear and manageable. The first booking page was initially created as a simple interface to establish the intended flow before adding the full Django form and database logic.

The final process separates booking into multiple stages so users are not presented with one large form. This also allows validation to happen at the correct point in the journey.

## Session Handling

The first booking step captures the booking type and, where relevant, the selected Treatment or Package database ID. 
After validation, only simple values are stored temporarily in the user's session rather than complete Django model objects. These values are then used to rebuild the booking information during later steps of the booking process.

This keeps the multi-step flow organised while avoiding premature database records before enough booking information has been collected.

## Member Spa Access Rule

Active Repose members receive complimentary spa access seven days a week as part of their annual membership.
When an authenticated user enters the booking process, the application checks their membership status. If the user has an active membership, Spa Access is excluded from the available booking options, since this service is already included in their membership.

This prevents members from unnecessarily purchasing spa access while keeping treatment and package bookings available.

## Membership Architecture

Membership is implemented as an optional upgrade to a normal user account rather than a separate authentication type.

A `Membership` record is connected to Django's existing `User` model through a `OneToOneField`. This keeps authentication simple while allowing membership-specific information and benefits to be linked directly to an account.

A membership stores its start date, end date and active status. After successful Stripe payment, the membership is created or updated for the authenticated user, with a validity period of 365 days from the activation date.

## Member Treatment Booking Rule

The 15% standalone treatment discount is intended to be a personal membership benefit.
To prevent a member from using their discount for several guests in one treatment booking, an active member is limited to one guest when booking a standalone treatment. Non-members can book treatments for multiple guests at the standard price.

This rule is enforced in the backend booking logic rather than relying only on the displayed form choices.

## Package Guest Rules

Packages can define how many guests are included in one package through the `guests_per_package` field.

For example, Repose for Two represents one package for two guests. Valid booking quantities are therefore restricted to multiples of two: 2, 4 or 6 guests.
This prevents a two-person package from being incorrectly booked for a single guest and ensures pricing can be calculated using the correct number of package units.

## Stripe Checkout & Webhooks

Stripe Checkout is used for booking and membership payments in test mode.

When a booking payment begins:

1. The booking is saved with a `pending` payment status.
2. A Stripe Checkout Session is created.
3. The booking ID is passed through `client_reference_id` so Stripe events can be matched to the correct database record.
4. The user is redirected to Stripe Checkout.
5. After successful payment, the success view retrieves the Checkout Session and verifies that Stripe reports the payment as paid.
6. A Stripe webhook independently processes Checkout events so the database can still be updated even if the user closes the browser or does not return to the success page.

Booking and membership Checkout Sessions are also recorded in the database with their Stripe Session ID, expected payment amount and currency. Before confirming a payment, the application verifies these details against the Stripe response. Processed sessions are tracked to prevent duplicate payment processing.

Webhook requests are verified using the Stripe signing secret stored in an environment variable.

<p align="center">
  <img
    src="documentation/testing/stripe-webhook-completed.png"
    alt="Stripe Dashboard showing delivery of the completed Checkout webhook event"
    width="500"
  >
</p>
<p align="center">
  <img
    src="documentation/testing/stripe-webhook-expired-2.png"
    alt="Stripe Dashboard showing an expired Checkout webhook event"
    width="500"
  >
</p>
<p align="center">
  <img
    src="documentation/testing/stripe-webhook-status.png"
    alt="Stripe Dashboard showing webhook event delivery statuses"
    width="500"
  >
</p>

The webhook listens for:

- `checkout.session.completed` - verifies successful booking and membership payments.
- `checkout.session.expired` - receives notifications about expired Checkout Sessions.
- `refund.created` - receives refund creation events.
- `refund.updated` - updates the recorded refund status.
- `refund.failed` - handles failed refund events.

Refund events are matched to the relevant CancellationRecord, allowing refund statuses to be updated and displayed in My Account.

## Payment Status Flow

The Booking model defines three payment states:

- `pending` - a booking has been created but payment has not yet been confirmed.
- `paid` - Stripe confirms that payment completed successfully.
- `cancelled` - a status defined in the Booking model, although it is not currently assigned automatically when a Checkout Session expires or the user leaves the payment flow.

The current Checkout process creates bookings with a `pending` status and updates them to `paid` after successful Stripe verification.

Cancelling an already-paid booking is handled separately: the original Booking record is deleted and a CancellationRecord is created to preserve cancellation details and track the refund.

A separate `failed` state was considered during development. It was removed because Stripe Checkout already handles card declines within the hosted checkout page and allows users to retry immediately. Keeping a separate Django failure flow would have duplicated Stripe's existing responsibility.


## Booking Management & Refund Architecture

Authenticated users can manage their own confirmed upcoming bookings through My Account.

Booking rescheduling updates the existing Booking record rather than creating a new reservation. The application validates that the booking belongs to the authenticated user, has been paid for and has not yet started. The new date and time are also validated against the permitted booking slots.

Booking cancellation follows a separate process. After the user confirms the cancellation, the original Booking record is deleted and a CancellationRecord is created to preserve the relevant booking details, Stripe payment reference and refund information.
When a Stripe payment reference is available, the application submits a refund request using an idempotency key to reduce the risk of duplicate refund requests.

Refund statuses are stored in the CancellationRecord model and can be updated through verified Stripe webhook events. This allows cancelled bookings to remain visible under Cancellations in My Account, even though the original Booking record has been removed.

The account view also uses timezone-aware date and time comparisons to separate upcoming and previous bookings. Once a booking's start time has passed, it moves to Previous Bookings and is no longer presented with rescheduling or cancellation options.


<p align="center">
  <img
    src="documentation/testing/stripe-refund-succeeded.png"
    alt="Stripe refund log confirming a successful refund"
    width="500"
  >
</p>


### Booking Rescheduling and Validation

Booking rescheduling is restricted to authenticated users and applies only to their own paid bookings that have not yet started.

The `BookingRescheduleForm` is linked to the existing Booking instance, allowing users to update the booking date and time without creating a new booking record or requiring another payment. The original service and number of guests remain unchanged.

Available booking times are determined by the booking type and, where applicable, the selected package's time period.
Django backend validation ensures that users cannot select past dates, past times on the current day or time slots that are not valid for the selected service.

After successful validation, the existing Booking record is updated, the user is redirected to My Account and a Django success message confirms the changes.

### Cancellation Confirmation and Duplicate Prevention

A JavaScript confirmation dialog is displayed before submitting a booking cancellation. Selecting Cancel stops the submission, while selecting OK proceeds with the cancellation.

Cancellation is restricted to authenticated users and applies only to their own paid bookings that have not yet started.
Additional backend safeguards prevent repeated cancellation requests from creating duplicate refunds. The cancellation process uses a database transaction and row locking to protect the booking during cancellation.

A separate CancellationRecord is created to preserve the cancellation and refund information before the original Booking record is deleted.
Once a booking has been cancelled, subsequent requests to cancel the same booking return an HTTP 404 response because the original Booking record no longer exists.

Stripe idempotency keys are also used to reduce the risk of duplicate refund requests.

An automated test, `test_booking_cannot_be_refunded_twice`, verifies that two consecutive cancellation requests result in only one CancellationRecord and one Stripe refund API call. The test also confirms that the second request returns HTTP 404.

---

# Design & Accessibility

## Navigation

The main navigation provides access to Home, About Us, Treatments, Packages, Membership and Booking. Authentication-specific links change depending on whether the user is signed in.

On smaller screens, navigation is displayed through a hamburger menu. JavaScript toggles the menu state and updates `aria-expanded`, while CSS controls the animation and visual transition from the hamburger icon to a close icon.

## Layout

Repose uses:

- A shared Django base template with a consistent header and footer.
- Reusable treatment, package, account and Home page cards.
- Reusable form and button components.
- Responsive grid layouts.
- Clear content sections separated with subtle borders and spacing.
- A mobile-first responsive design.

### Colour Scheme

The Repose colour palette was selected to create a calm, understated and editorial spa aesthetic.

The main colours are stored as CSS custom properties:

```css
--color-background: #e8e7e7;
--color-text: #1a1a1a;
--color-primary: #ffffff;
--color-secondary: #333333;
--color-accent: #040495;
--color-highlight: #dfddd1;
```

<p align="center">
  <img
    src="documentation/images/features/color-palette.png"
    alt="Repose Spa & Wellness colour palette"
    width="900"
  >
</p>

### Typography

Repose uses two Google Fonts:

- **Cormorant Garamond** for the main interface and content.
- **Great Vibes** for the Repose brand wordmark.

Georgia and Times New Roman are used selectively for certain form controls and small metadata where browser rendering is clearer and more consistent.

### Responsive Design

Repose was developed using a mobile-first approach. Base styles are written for smaller screens and progressively enhanced through `min-width` media queries.

The main breakpoints currently used are:

```css
435px
555px
700px
900px
1168px
1265px
```

These breakpoints were chosen based on where individual layouts required more space rather than forcing every component to use one universal breakpoint. For example, the full desktop navigation remains visible until the available space becomes too narrow, at which point it changes directly to the hamburger menu.

Responsive behaviour includes:

- Hamburger navigation on smaller screens.
- Single-column service and Home card layouts on mobile.
- Two-column card grids on larger screens.
- Responsive forms and action buttons.
- Footer layout changing from stacked content to a single row.
- Responsive hero imagery, typography and spacing.

Detailed responsive testing is documented in [TESTING.md](TESTING.md).

### Accessibility

Accessibility considerations include:

- Semantic HTML elements and heading structure.
- Descriptive form labels.
- Backend validation in addition to browser-level constraints.
- Keyboard-accessible links and buttons.
- `:focus-visible` styles for interactive elements.
- `aria-label`, `aria-controls` and `aria-expanded` on the mobile navigation toggle.
- Alternative text for meaningful images.
- Reduced-motion support for the hero animation through `prefers-reduced-motion`.
- Clear colour contrast between text, controls and backgrounds.
- A custom 404 page that provides a clear route back to the website.

---

# User Stories

### Visitor User Stories

| User Story | Outcome |
| --- | --- |
| As a visitor, I want to understand what Repose offers so that I can decide whether the spa suits my needs. | The Home, About, Treatments, Packages and Membership pages explain the available services. |
| As a visitor, I want to browse treatments so that I can compare available options. | Treatments are grouped by category with descriptions, duration and price. |
| As a visitor, I want to browse spa packages so that I can choose a combined experience. | Package cards show descriptions, inclusions and price. |
| As a visitor, I want to understand the membership benefits before joining. | The Membership page describes access, discounts and annual pricing. |
| As a visitor, I want to make a booking online so that I do not need to contact the spa manually. | A multi-step booking flow is available. |
| As a visitor, I want invalid choices to be prevented so that I can complete a valid booking. | Backend validation checks service selection, dates, times and guest rules. |
| As a visitor, I want to register so that I can access personalised features. | A Registration page is available. |
| As a visitor, I want the site to work on my device. | The website uses a mobile-first responsive layout. |

### Registered User Stories

| User Story | Outcome |
| --- | --- |
| As a registered user, I want to log in securely so that I can access my account information. | Django authentication provides login and logout functionality. |
| As a registered user, I want to view my upcoming bookings so that I can remember what I have reserved. | Confirmed future bookings appear under My Account. |
| As a registered user, I want to view previous bookings so that I have a simple booking history. | Bookings whose start time has passed are displayed under Previous Bookings in My Account. |
| As a registered user, I want to reschedule an upcoming booking so that I can change my visit without making a new reservation. | Eligible upcoming bookings can be rescheduled through My Account, with date and time validation and a confirmation message after successful changes. |
| As a registered user, I want to cancel an upcoming booking so that I can manage changes to my plans. | Eligible upcoming bookings can be cancelled through My Account using a confirmation process, with refund handling through Stripe. |
| As a registered user, I want to view my cancelled bookings and refund statuses so that I can follow the progress of a cancellation. | The Cancellations section in My Account displays cancellation history and the current refund status. |
| As a registered user, I want to purchase a membership so that I can access member benefits. | Stripe Checkout activates a Membership record linked to the user. |
| As a registered user, I want to see whether my membership is active. | My Account displays membership status and validity dates. |


### Member User Stories

| User Story | Outcome |
| --- | --- |
| As a member, I want my treatment discount applied automatically so that I receive the correct price. | Eligible standalone treatments receive a 15% discount. |
| As a member, I want my benefit to remain personal to my membership. | Member treatment bookings are limited to one guest when the discount applies. |
| As a member, I want to access the spa without making a separate booking so that I can use my complimentary membership benefit. | Active members receive complimentary spa access seven days a week, and the Spa Access booking option is removed from their booking flow. |

### Administrator / Site Owner User Stories

| User Story | Outcome |
| --- | --- |
| As an administrator, I want to manage treatments so that service information remains accurate. | Treatment records can be managed in Django Admin. |
| As an administrator, I want to manage packages so that inclusions and pricing can be updated. | Package records can be managed in Django Admin. |
| As an administrator, I want to review bookings so that customer reservations can be managed. | Booking records are available in Django Admin. |
| As an administrator, I want to manage memberships so that active membership records can be reviewed. | Membership records are available in Django Admin. |
| As the site owner, I want payment confirmations to be verified reliably so that bookings are not marked as paid without a successful transaction. | Stripe Checkout Sessions are verified against stored payment details, and successful payments update the corresponding booking or membership through the success view or Stripe webhooks. |
| As an administrator, I want to review cancellation records and refund statuses so that I can monitor cancelled bookings and assist customers when necessary. | CancellationRecord entries and their associated refund information can be reviewed through Django Admin. |


---

# Future Features & Improvements

Possible future improvements include:

- **Email-based login** - allow customers to sign in with their email address rather than Django's default username-based authentication.
- **Back navigation within the booking flow** - allow users to return to earlier booking steps while preserving session data.
- **Booking confirmation emails** - send transactional confirmation emails after successful booking and membership payments.
- **Live availability and capacity management** - track how many places remain for each date and time slot and prevent overbooking.
- **Treatment or package preselection** - automatically preselect the relevant treatment or package when a user enters the booking flow through a service card, reducing the number of steps required.
- **Online membership payment plans** - allow users to choose between a one-time annual payment and supported instalment options.
- **Expanded member area** - provide additional membership offers and account management.
- **Real payment mode** - move Stripe from test mode to live mode if the project were used by a real business.
- **Automated booking reminders** - send reminders before upcoming appointments.
- **More detailed administrative availability controls** - allow staff to block specific dates or time slots.
- **Automatic membership expiration and renewal** - automatically update membership status when the end date is reached, ensure expired memberships are displayed correctly in My Account and allow users to renew their membership.
- **Improved handling of abandoned payments** - automatically update unpaid bookings when Stripe Checkout is cancelled or expires, allowing administrators to distinguish abandoned payments from bookings still awaiting payment.

---

# Entity Relationship Diagram

The Entity Relationship Diagram below provides an overview of the seven custom Django models used in Repose Spa & Wellness, together with Django's built-in User model.

The diagram illustrates the main database relationships and key fields. A complete description of each model is provided in the Data Model section.

<p align="center">
  <a href="documentation/images/features/repose-erd.png">
    <img
      src="documentation/images/features/repose-erd.png"
      alt="Entity Relationship Diagram showing seven Django models, the User model and their database relationships"
      width="600"
    >
  </a>
</p>

The main relationships are:

- A User can have multiple Bookings, while bookings can also be made without an authenticated account.
- A User can have one Membership, multiple CancellationRecords and multiple MembershipCheckoutSessions.
- A Booking can reference a Treatment or Package, depending on the selected booking type. Spa Access bookings do not require either relationship.
- A Booking can have multiple BookingCheckoutSessions, allowing Stripe Checkout attempts to be tracked and verified.
- A CancellationRecord preserves the original booking ID and refund information after the associated Booking record has been deleted.

The `original_booking_id` fields in CancellationRecord and BookingCheckoutSession are stored numeric identifiers rather than ForeignKey relationships. This allows historical information to remain available after the original booking is deleted.

The diagram was generated using [Graphviz](https://graphviz.org/).

---

# Data Model

Repose uses a relational database with seven custom Django models across the services, bookings and memberships applications, alongside Django's built-in User model for authentication.

Relationships between models are defined using ForeignKey and OneToOneField relationships to maintain data integrity and associate bookings, memberships and payment records with the relevant users and services.

The tables below document each model's fields, data types and relevant properties, including field lengths, choices, defaults, constraints and deletion behaviour.

### Treatment

The `Treatment` model stores standalone spa treatments.

| Field | Type | Properties | Purpose |
|---|---|---|---|
| `name` | CharField | `max_length=100` | Treatment name |
| `description` | TextField | — | Treatment description |
| `category` | CharField | `max_length=20`, choices: `massage`, `body`, `facial` | Treatment category |
| `duration` | PositiveIntegerField | — | Treatment duration in minutes |
| `price` | DecimalField | `max_digits=6`, `decimal_places=2` | Treatment price |
| `is_active` | BooleanField | `default=True` | Controls whether the treatment is available on the website |

### Package

The `Package` model stores combined spa experiences.

| Field | Type | Properties | Purpose |
|---|---|---|---|
| `name` | CharField | `max_length=100` | Package name |
| `description` | TextField | — | Package description |
| `included` | TextField | — | Included items entered one per line |
| `price` | DecimalField | `max_digits=6`, `decimal_places=2` | Package price |
| `guests_per_package` | PositiveIntegerField | `default=1` | Number of guests represented by one package |
| `duration` | PositiveIntegerField | — | Package duration in minutes |
| `time_period` | CharField | `max_length=20`, choices: `flexible`, `morning`, `afternoon`, `evening`, `default="flexible"` | Controls valid booking times |
| `is_active` | BooleanField | `default=True` | Controls whether the package is available |

The `included_items` property uses `splitlines()` to convert the stored text into a clean Python list for template display.

### Booking

The `Booking` model stores customer bookings and payment status.

| Field | Type | Properties | Purpose |
|---|---|---|---|
| `user` | ForeignKey (User) | `on_delete=SET_NULL`, `null=True`, `blank=True`, `related_name="bookings"` | Links the booking to an authenticated user when available; allows guest bookings |
| `booking_type` | CharField | `max_length=20`, choices: `spa`, `treatment`, `package` | Identifies the selected booking type |
| `payment_status` | CharField | `max_length=20`, choices: `pending`, `paid`, `cancelled`, `default="pending"` | Tracks booking payment status |
| `stripe_payment_intent_id` | CharField | `max_length=255`, `unique=True`, `null=True`, `blank=True` | Stores the Stripe PaymentIntent reference for payment and refund processing |
| `treatment` | ForeignKey (Treatment) | `on_delete=SET_NULL`, `null=True`, `blank=True` | Links the booking to a treatment when applicable |
| `package` | ForeignKey (Package) | `on_delete=SET_NULL`, `null=True`, `blank=True` | Links the booking to a package when applicable |
| `number_of_guests` | PositiveIntegerField | `default=1` | Number of guests included in the booking |
| `guest_first_name` | CharField | `max_length=50` | First name of the booking contact |
| `guest_last_name` | CharField | `max_length=50` | Last name of the booking contact |
| `guest_email` | EmailField | — | Contact email address for the booking |
| `booking_date` | DateField | — | Scheduled booking date |
| `booking_time` | TimeField | — | Scheduled booking start time |
| `created_at` | DateTimeField | `auto_now_add=True` | Timestamp when the booking was created |

The `duration_minutes` property calculates the booking duration based on the selected service. Spa Access uses a fixed duration of 180 minutes, while treatment and package durations are retrieved from their related database records.

The user, treatment and package relationships use `SET_NULL`, allowing bookings to retain their remaining information if a related record is removed.

### CancellationRecord

The `CancellationRecord` model preserves booking cancellation details and refund information after the original Booking record has been deleted.

| Field | Type | Properties | Purpose |
|---|---|---|---|
| `original_booking_id` | PositiveBigIntegerField | `unique=True` | Stores the unique ID of the original deleted booking |
| `user` | ForeignKey (User) | `on_delete=SET_NULL`, `null=True`, `blank=True`, `related_name="cancellation_records"` | Links the cancellation history to the relevant user |
| `booking_date` | DateField | — | Original booking date |
| `booking_time` | TimeField | — | Original booking time |
| `service_name` | CharField | `max_length=150`, `blank=True`, `default=""` | Name of the cancelled spa access, treatment or package |
| `stripe_payment_intent_id` | CharField | `max_length=255`, `null=True`, `blank=True` | Reference to the original Stripe payment |
| `stripe_refund_id` | CharField | `max_length=255`, `unique=True`, `null=True`, `blank=True` | Unique Stripe refund reference, when available |
| `refund_status` | CharField | `max_length=20`, choices: `processing`, `pending`, `requires_action`, `succeeded`, `failed`, `canceled`, `needs_review`; `default="processing"` | Tracks refund processing, success, failure and other refund states |
| `refund_amount` | PositiveIntegerField | `null=True`, `blank=True` | Refund amount recorded in the smallest currency unit, such as pence |
| `currency` | CharField | `max_length=3`, `default="gbp"` | Currency used for the refund |
| `created_at` | DateTimeField | `auto_now_add=True` | Timestamp when the cancellation record was created |
| `updated_at` | DateTimeField | `auto_now=True` | Timestamp of the latest record update |

The original booking ID is stored as a separate numeric field rather than a ForeignKey because the Booking record is deleted during cancellation.

The model allows cancellation history and refund statuses to remain accessible through My Account and Django Admin.

### BookingCheckoutSession

The `BookingCheckoutSession` model stores Stripe Checkout Session information associated with booking payments.

| Field | Type | Properties | Purpose |
|---|---|---|---|
| `booking` | ForeignKey (Booking) | `on_delete=SET_NULL`, `null=True`, `blank=True`, `related_name="checkout_sessions"` | Links the Checkout Session to its booking when the booking still exists |
| `original_booking_id` | PositiveBigIntegerField | — | Preserves the original booking ID independently of the ForeignKey |
| `stripe_session_id` | CharField | `max_length=255`, `unique=True` | Unique Stripe Checkout Session identifier |
| `expected_amount` | PositiveIntegerField | — | Expected payment amount in pence |
| `currency` | CharField | `max_length=3`, `default="gbp"` | Expected payment currency |
| `processed_at` | DateTimeField | `null=True`, `blank=True` | Records when the Checkout Session was successfully processed |
| `created_at` | DateTimeField | `auto_now_add=True` | Timestamp when the Checkout Session record was created |

The booking relationship uses `SET_NULL`, allowing Checkout Session records to remain available if the related Booking record is deleted.

Stored Checkout Session information is used to verify payment amounts, currency and booking references before confirming payments. The `processed_at` field also helps prevent duplicate payment processing.

### Membership

The `Membership` model represents an annual Repose membership and is linked one-to-one with a user account.

| Field | Type | Properties | Purpose |
|---|---|---|---|
| `user` | OneToOneField (User) | `on_delete=CASCADE`, `related_name="membership"` | Connects one membership record to one user account |
| `start_date` | DateField | — | Membership activation date |
| `end_date` | DateField | — | Membership expiration date |
| `is_active` | BooleanField | `default=True` | Stores the membership's active-status flag |

The membership is linked to the user through a OneToOneField with `CASCADE` deletion. Memberships are created or updated after successful Stripe payment, with an end date calculated as 365 days after activation.

The `is_active` field is not currently updated automatically when the membership expires. Date validation is used when applying certain membership-specific booking benefits, while automatic membership expiration is planned as a future improvement.

### MembershipCheckoutSession

The `MembershipCheckoutSession` model stores Stripe Checkout Session information for annual membership purchases.

| Field | Type | Properties | Purpose |
|---|---|---|---|
| `user` | ForeignKey (User) | `on_delete=CASCADE`, `related_name="membership_checkout_sessions"` | Links the membership payment session to the authenticated user |
| `stripe_session_id` | CharField | `max_length=255`, `unique=True` | Unique Stripe Checkout Session identifier |
| `expected_amount` | PositiveIntegerField | — | Expected membership payment amount in pence |
| `currency` | CharField | `max_length=3`, `default="gbp"` | Expected payment currency |
| `processed_at` | DateTimeField | `null=True`, `blank=True` | Records when the membership payment was successfully processed |
| `created_at` | DateTimeField | `auto_now_add=True` | Timestamp when the Checkout Session record was created |

The user relationship uses `CASCADE` deletion.

The model allows the application to verify successful membership payments against the expected amount, currency and user before activating the membership. Processed sessions are tracked to prevent duplicate payment processing.

---

# Technologies Used

### Languages

- **HTML5** - page structure and semantic content.
- **CSS3** - custom styling, responsive design, animations and layout.
- **JavaScript** - hamburger navigation, dynamic booking fields, date picker interaction and booking cancellation confirmation dialogs.
- **Python** - server-side application logic and validation.

### Frameworks and Libraries

| Technology | Purpose |
| --- | --- |
| Django 4.2.30 | Full-stack web framework |
| Stripe | Hosted Checkout, payment verification, refunds and webhook processing |
| Gunicorn | Production web server |
| WhiteNoise | Static-file serving in production |
| dj-database-url | Production database configuration |
| psycopg2-binary | PostgreSQL database adapter |
| python-dotenv | Loads environment variables from a local `.env` file during development |

### Database

| Environment | Database |
| --- | --- |
| Local development | SQLite |
| Production | PostgreSQL through Heroku Postgres |

### Tools

| Tool | Purpose |
| --- | --- |
| Git | Version control |
| GitHub | Repository hosting and deployment integration |
| Visual Studio Code | Development environment |
| Chrome Developer Tools | Debugging and responsive testing |
| Django Admin | Database administration |
| Heroku | Deployment and production hosting |
| Stripe Dashboard | Checkout and webhook configuration |
| Stripe CLI | Local webhook forwarding and payment testing |

---

# Testing

Detailed testing documentation is available in

[TESTING.md](TESTING.md)

Testing includes:

- Manual feature testing based on the user stories.
- CRUD testing for administrators and registered users.
- Authentication testing.
- Booking validation testing.
- Booking rescheduling and cancellation testing.
- Booking ownership and permission testing.
- Membership functionality testing.
- Stripe Checkout and webhook testing.
- Stripe refund and refund webhook testing.
- Responsive testing.
- Browser compatibility testing.
- Accessibility testing.
- HTML validation.
- CSS validation.
- JavaScript validation.
- Python linting.
- Lighthouse testing.
- Automated Django unit and integration testing.

The project also includes 53 automated tests using Django's built-in testing framework. These cover booking creation and validation, rescheduling, cancellation, authentication, membership restrictions, payment verification, refund handling and protection against duplicate transactions.

Stripe API responses and webhook events are mocked where appropriate during automated testing. Additional manual testing was performed using Stripe in test mode.

---

# Bugs

### Fixed Bugs

The following issues were identified and resolved during development.

| Bug | Cause | Solution |
| --- | --- | --- |
| Treatments appeared under the wrong category | The template initially looped through all treatments without separating them by category. | The view was updated to filter Massage, Body Treatments and Facials separately, with individual template loops. |
| Past booking dates could be selected | The booking date field initially had no minimum date and no backend rejection of past values. | Added a minimum date to the widget and backend `clean_booking_date()` validation. |
| Same-day time validation used the wrong local time | Validation relied on the project's previous timezone configuration. | Set the project timezone to `Europe/London` and used timezone-aware `localdate()` and `localtime()` checks. |
| Repose for Two could be selected for an invalid guest quantity | All packages originally shared the same 1-6 guest choices. | Added `guests_per_package` and generated valid guest choices in multiples of the package size. |
| Booking could continue without a selected treatment or package | Selecting a booking type did not guarantee that the corresponding service had been selected. | Added custom `BookingForm.clean()` validation requiring the relevant service. |
| Successful Stripe payment remained pending in Django | Stripe payment succeeded but the success flow did not initially update the related booking. | Added the Checkout Session ID to the success URL, retrieved the Stripe session and updated the booking after confirming `payment_status == "paid"`. |
| Stripe membership success raised an `AttributeError` | Stripe metadata was returned as a `StripeObject`, while the code attempted to use dictionary `.get()` access. | Converted Stripe metadata using `.to_dict()` and used Stripe-compatible access for other session values. |
| Missing `{% endif %}` in `membership.html` | A conditional block was not closed correctly. | Added the missing template closing tag and verified the page rendered correctly. |
| Heroku Django Admin returned a server error | Heroku initially deployed the project with Python 3.14.8, which caused compatibility problems in the project environment. | Added a root `.python-version` file specifying Python 3.12 and redeployed the application. |
| Booking review buttons became vertically misaligned on wider screens | `.review-payment` inherited bottom padding, making its flex-item box taller than the neighbouring Cancel link when the action container switched to a row. | Removed `.review-payment` from the shared bottom-padding rule so both actions align correctly. |
| 404 page appeared unstyled during local `DEBUG=False` testing | Local Django development server static-file behaviour differs when debug mode is disabled. | Verified the custom 404 page in the deployed Heroku environment where WhiteNoise serves static assets correctly. |
| Started bookings remained under Upcoming Bookings | My Account initially separated upcoming and previous bookings using only the booking date. Bookings scheduled for earlier on the current day therefore continued to display Reschedule and Cancel buttons, even though the backend correctly rejected these actions with HTTP 404. | Updated the account view to compare both the booking date and start time using timezone-aware values and Django Q objects. Bookings are now displayed under Previous Bookings once their start time has passed, removing the unavailable actions from the interface. |


### Current Limitations

The following limitations remain in the current implementation and may be addressed in future development:

- Stripe remains in test mode and does not process real money.
- Booking availability does not yet track real spa capacity for individual time slots.
- Membership payment plans must be arranged directly with the spa rather than through the website.
- Yoga class booking is handled outside the current web application.
- The multi-step booking flow does not currently include a Back button between every stage.
- **Expired Checkout Sessions** - Stripe sends `checkout.session.expired` webhook events, but the application does not currently update the associated Booking record automatically. Unpaid bookings therefore remain in the database with a `pending` payment status.
- **Automatic membership expiration** - membership benefits are checked against the membership validity dates during booking, but the `is_active` field is not automatically updated when the membership expires. Expired memberships may therefore still appear active on account and membership pages.


---

# Deployment

Repose Spa & Wellness is deployed on Heroku and uses PostgreSQL in production.

The deployed application uses:

- **Heroku** for cloud hosting.
- **Heroku Postgres** for the production relational database.
- **Gunicorn** as the production web server.
- **WhiteNoise** for static-file serving.
- **Stripe** in test mode for payments.
- Environment variables for sensitive Django and Stripe configuration.

The deployed application can be viewed here:

- [Repose Spa & Wellness Live Site](https://repose-cff44b1bb103.herokuapp.com/)

### Version Control

Git was used throughout development, with GitHub used as the remote repository.

The project was developed through small, descriptive commits. The Heroku application is connected to the GitHub repository so updates to the deployment branch can be deployed automatically.

### Deployment Preparation

Production dependencies include:

```text
gunicorn
psycopg2-binary
dj-database-url
whitenoise
stripe
```

The exact installed versions are stored in `requirements.txt`.

A `Procfile` in the project root tells Heroku how to start the application:

```text
web: gunicorn config.wsgi
```

A `.python-version` file is used to define the supported Python runtime:

```text
3.12
```

### Environment Variables

Sensitive values are stored as Heroku Config Vars and are not committed to GitHub.

| Key | Purpose |
| --- | --- |
| `SECRET_KEY` | Django secret key |
| `DEBUG` | Controls Django debug mode; set to `False` in production |
| `DATABASE_URL` | Production PostgreSQL connection, provided through Heroku Postgres |
| `STRIPE_PUBLIC_KEY` | Stripe test publishable key |
| `STRIPE_SECRET_KEY` | Stripe test secret key |
| `STRIPE_WEBHOOK_SECRET` | Verifies incoming Stripe webhook requests |

### Static Files

WhiteNoise is used to serve static assets in production.

The WhiteNoise middleware is placed after Django's security middleware in `settings.py`, and a static root is configured so Django can collect production assets.

Static files are collected during deployment using Django's `collectstatic` process.

### Stripe Webhook Configuration

A Stripe webhook endpoint is configured for the deployed application at:

```text
/stripe/webhook/
```

The endpoint listens for:

```text
checkout.session.completed
checkout.session.expired
refund.created
refund.updated
refund.failed
```

The deployed webhook signing secret is stored securely as a Heroku environment variable.

During local development, Stripe CLI can forward events to the local Django server for webhook testing.

### Heroku Deployment Steps

1. Create a new Heroku application.
2. Add Heroku Postgres to the application.
3. Add the required Config Vars in Heroku Settings.
4. Confirm the project contains `requirements.txt`, `Procfile` and `.python-version`.
5. Connect the Heroku application to the GitHub repository through the Deploy tab.
6. Select the `main` branch.
7. Enable automatic deployment or deploy the branch manually.
8. Run database migrations in the production environment.
9. Create a Django superuser for administration.
10. Load the initial services fixture into the production database.
11. Configure the production Stripe webhook and add its signing secret to Heroku.
12. Open the deployed application and test the booking, membership, static files, admin interface and payment flow.

The initial Repose service data is stored in a Django fixture:

```text
services/fixtures/services_data.json
```

The fixture can be loaded into a new environment with:

```bash
python manage.py loaddata services_data
```

> The fixture should only be loaded when required to avoid duplicate or conflicting initial records.

### Local Development

To run Repose locally, Python and Git must be installed.

#### Cloning

1. Open the Repose GitHub repository.
2. Select **Code** and copy the HTTPS, SSH or GitHub CLI URL.
3. Clone the repository:

   ```bash
   git clone https://github.com/Fannyhenriques/milestone-project-4.git
   ```

4. Enter the project directory:

   ```bash
   cd milestone-project-4
   ```

5. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

6. Activate the virtual environment.

   macOS / Linux:

   ```bash
   source venv/bin/activate
   ```

   Windows:

   ```bash
   venv\Scripts\activate
   ```

7. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

8. Configure the required environment variables for local development.

9. Apply migrations:

   ```bash
   python manage.py migrate
   ```

10. Load the service fixture if required:

    ```bash
    python manage.py loaddata services_data
    ```

11. Create a superuser if administrator access is required:

    ```bash
    python manage.py createsuperuser
    ```

12. Start the development server:

    ```bash
    python manage.py runserver
    ```

13. Open:

    ```text
    http://127.0.0.1:8000/
    ```

The local project uses SQLite by default unless a different database connection is configured.

### Forking

To create an independent copy of the repository:

1. Log in to GitHub.
2. Open the Repose repository.
3. Select **Fork**.
4. Choose the account where the fork should be created.
5. GitHub creates an independent copy that can be modified without affecting the original repository.

---

# Credits

### Code and Documentation

- [Django 4.2 Documentation](https://docs.djangoproject.com/en/4.2/) - Reference for models, forms, views, authentication, sessions, validation, admin and timezone handling.
- [Stripe Documentation](https://docs.stripe.com/) - Reference for Checkout Sessions, test payments, metadata, webhooks and payment events.
- [Django ModelForm Documentation](https://docs.djangoproject.com/en/4.2/topics/forms/modelforms/) - Reference for updating existing model instances through forms, used in booking rescheduling.
- [Django Database Transactions](https://docs.djangoproject.com/en/4.2/topics/db/transactions/) - Reference for atomic database operations during booking cancellation and payment processing.
- [Django QuerySet API](https://docs.djangoproject.com/en/4.2/ref/models/querysets/) - Reference for database queries, filtering and `select_for_update()` row locking.
- [Stripe Refund API](https://docs.stripe.com/api/refunds/create) - Reference for creating refunds using the original PaymentIntent.
- [Stripe Idempotent Requests](https://docs.stripe.com/api/idempotent_requests) - Reference for preventing duplicate refund requests.
- [Stripe Webhook Documentation](https://docs.stripe.com/webhooks) - Reference for webhook signature verification, payment events and refund status updates.
- [Heroku Dev Center](https://devcenter.heroku.com/) - Reference for deployment, Config Vars, Python runtime configuration and Heroku Postgres.
- [WhiteNoise Documentation](https://whitenoise.readthedocs.io/) - Reference for production static file handling.
- [Gunicorn Documentation](https://gunicorn.org/) - Reference for production web server configuration.
- [dj-database-url](https://github.com/jazzband/dj-database-url) - Reference for configuring the production database from `DATABASE_URL`.
- [MDN Web Docs](https://developer.mozilla.org/) - Reference for HTML, CSS, JavaScript, responsive design and accessibility.
- [Stack Overflow - Making the HTML date input fully clickable](https://stackoverflow.com/questions/67967129/how-can-i-make-the-whole-html-date-field-clickable) - Reference for making the full calendar/date input clickable rather than only the browser calendar icon.
- Code Institute course material - Django structure, testing and deployment.

### Development and Testing Tools

- **Chrome Developer Tools / Inspector** - Used for debugging, responsive testing, layout inspection and checking browser behaviour.
- **Chrome Canary** - Used for additional Lighthouse testing and performance comparisons.
- [W3C HTML Validator](https://validator.w3.org/nu/) - HTML validation.
- [W3C CSS Validator](https://jigsaw.w3.org/css-validator/) - CSS validation.
- [JSHint](https://jshint.com/) - JavaScript validation and linting.
- **Code Institute Python Linter** - Python code validation against PEP 8 standards.
- [Flake8](https://flake8.pycqa.org/) - Additional Python linting and style validation.
- **Django Test Framework** - Automated unit and integration testing using Django's built-in test runner.
- [Lighthouse](https://developer.chrome.com/docs/lighthouse/) - Performance, accessibility, best practices and SEO testing.
- **Stripe Dashboard** - Testing payments, refunds and webhook event delivery.
- **Stripe CLI** - Local webhook forwarding and Stripe integration testing.
- **Django Admin** - Manual verification of booking, cancellation, membership and payment records.

### Content

ChatGPT was used to help refine and structure some written content throughout the project.

### Design & Planning

- [Graphviz](https://graphviz.org/) - used to create the updated Entity Relationship Diagram.
- [Am I Responsive?](https://ui.dev/amiresponsive) - used to create the responsive website preview displayed at the top of the README.
- [Coolors](https://coolors.co/) - used to display colour palette.
- [FreeWWW](https://www.freewww.com/) - used for wireframes.

### Media

- [Unsplash](https://unsplash.com/) - used for spa and wellness photography.
- [Pexels](https://www.pexels.com/) - used for spa and wellness photography.
- [Flaticon](https://www.flaticon.com/) - used for all icons throughout the website.


Images were resized or cropped where required to fit hero images, cards and responsive layouts.

---
