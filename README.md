# Ex08 CAMU Schedule using Bootstrap
## Date: 17-12-2026

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the ```<head>``` section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :
```html
<html>
<head>
    <title>CAMU Schedule</title>
    <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.1/css/bootstrap.min.css">
    <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.7.1/jquery.min.js"></script>
    <script src="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.1/js/bootstrap.min.js"></script>
</head>
<body>
    <div class="container">
        <div class="page-header text-center">
            <h1 class="text-primary">CAMU SCHEDULE - NARASIMHAN RM (26019371)</h1>
            <p class="text-muted">Saveetha Engineering College</p>
        </div>

        <div class="table-responsive">
            <table class="table table-bordered text-center">
                <tr class="bg-primary">
                    <th>DAY / TIME</th>
                    <th>8:00 AM - 9:29 AM</th>
                    <th>9:45 AM - 11:15 AM</th>
                    <th>11:30 AM - 12:15 PM</th>
                    <th>12:15 PM - 12:59 PM</th>
                    <th>1:15 PM - 2:45 PM</th>
                    <th>3:00 PM - 4:30 PM</th>
                </tr>
                <tr class="bg-success">
                    <th>MONDAY</th>
                    <td>COMENG</td>
                    <td>PYT</td>
                    <td>PYT</td>
                    <td>FREE SLOT</td>
                    <td>BEEE</td>
                    <td>CA</td>
                </tr>
                <tr class="bg-info">
                    <th>TUESDAY</th>
                    <td>SCOFT-MM</td>
                    <td>EMPD</td>
                    <td>CDS</td>
                    <td>EMPD</td>
                    <td>PYT</td>
                    <td>FREE SLOT</td>
                </tr>
                <tr class="bg-warning">
                    <th>WEDNESDAY</th>
                    <td>PYT</td>
                    <td>FREE SLOT</td>
                    <td>COMENG</td>
                    <td>CA</td>
                    <td>COMENG</td>
                    <td>EMPD</td>
                </tr>
                <tr class="bg-danger">
                    <th>THURSDAY</th>
                    <td>SCOFT-MM</td>
                    <td>BEEE</td>
                    <td>PYT</td>
                    <td>FREE SLOT</td>
                    <td>CDS</td>
                    <td>SCOFT-MM</td>
                </tr>
                <tr class="bg-success">
                    <th>FRIDAY</th>
                    <td>CA</td>
                    <td>FREE SLOT</td>
                    <td>SCOFT-MM</td>
                    <td>PYT</td>
                    <td>FWAD</td>
                    <td>FREE SLOT</td>
                </tr>
                <tr class="bg-info">
                    <th>SATURDAY</th>
                    <td>EMPD</td>
                    <td>FWAD</td>
                    <td>FREE SLOT</td>
                    <td>COMENG</td>
                    <td>FWAD</td>
                    <td>BEEE</td>
                </tr>
            </table>
        </div>

        <br>
        <h3 class="text-center text-primary">SUBJECT DETAILS</h3>

        <div class="table-responsive">
            <table class="table table-bordered text-center">
                <tr class="bg-primary">
                    <th>S.NO</th>
                    <th>SUBJECT CODE</th>
                    <th>SUBJECT NAME</th>
                </tr>
                <tr class="bg-success">
                    <td>1</td>
                    <td>19AI414</td>
                    <td>Fundamentals of Web Application Development (FWAD)</td>
                </tr>
                <tr class="bg-info">
                    <td>2</td>
                    <td>19AI303</td>
                    <td>Engineering Mechanics and Product Development (EMPD)</td>
                </tr>
                <tr class="bg-warning">
                    <td>3</td>
                    <td>19AI301</td>
                    <td>Python Programming (PYT)</td>
                </tr>
                <tr class="bg-danger">
                    <td>4</td>
                    <td>19EE305</td>
                    <td>Basic Electrical, Electronics and Measurement Engineering (BEEE)</td>
                </tr>
                <tr class="bg-success">
                    <td>5</td>
                    <td>19CS305</td>
                    <td>Computer Architecture (CA)</td>
                </tr>
                <tr class="bg-info">
                    <td>6</td>
                    <td>19EY708</td>
                    <td>Career Development Skills (CDS)</td>
                </tr>
                <tr class="bg-warning">
                    <td>7</td>
                    <td>19EN101</td>
                    <td>Communicative English (COMENG)</td>
                </tr>
                <tr class="bg-danger">
                    <td>8</td>
                    <td>19AI302</td>
                    <td>Soft Computing and Machine Modelling (SCOFT-MM)</td>
                </tr>
            </table>
        </div>

        <footer class="text-center">
            <hr>
            <p>&copy; 2026 NARASIMHAN RM (26019371) - Saveetha Engineering College</p>
        </footer>
    </div>
</body>
</html>
```


## OUTPUT:

![alt text](<Screenshot (49).png>)

## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
