"""
Disease Service
================
This module contains the knowledge base that maps model output class
names (e.g. "Tomato___Early_blight") to human-friendly information:
disease name, affected crop, severity, description, symptoms,
treatment and prevention tips.

This is based on the well-known PlantVillage dataset class structure
(38 classes), which is the most common dataset used to train plant
disease detection models (.h5 Keras models). If your model was trained
on a different class set, update CLASS_NAMES and DISEASE_INFO below to
match your model's output classes/order.
"""

from typing import Dict, Any, List

# -----------------------------------------------------------------------
# CLASS_NAMES: the ordered list of class labels your model was trained on.
# The index of this list MUST match the order of the output neurons of
# plant_model.h5 (i.e. CLASS_NAMES[argmax(prediction)] = predicted class).
#
# This is the standard 38-class PlantVillage ordering. If your model uses
# a different number of classes, replace this list accordingly.
# -----------------------------------------------------------------------
CLASS_NAMES: List[str] = [
    "Apple___Apple_scab",
    "Apple___Black_rot",
    "Apple___Cedar_apple_rust",
    "Apple___healthy",
    "Blueberry___healthy",
    "Cherry_(including_sour)___Powdery_mildew",
    "Cherry_(including_sour)___healthy",
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot",
    "Corn_(maize)___Common_rust_",
    "Corn_(maize)___Northern_Leaf_Blight",
    "Corn_(maize)___healthy",
    "Grape___Black_rot",
    "Grape___Esca_(Black_Measles)",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
    "Grape___healthy",
    "Orange___Haunglongbing_(Citrus_greening)",
    "Peach___Bacterial_spot",
    "Peach___healthy",
    "Pepper,_bell___Bacterial_spot",
    "Pepper,_bell___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Raspberry___healthy",
    "Soybean___healthy",
    "Squash___Powdery_mildew",
    "Strawberry___Leaf_scorch",
    "Strawberry___healthy",
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites Two-spotted_spider_mite",
    "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]


# -----------------------------------------------------------------------
# DISEASE_INFO: detailed information for each class.
# Keys must match entries in CLASS_NAMES.
# Each entry provides: name, affectedCrop, severity, description,
# symptoms, treatment, prevention.
#
# A DEFAULT_HEALTHY_INFO and DEFAULT_UNKNOWN_INFO are used as fallbacks.
# -----------------------------------------------------------------------
DISEASE_INFO: Dict[str, Dict[str, Any]] = {
    "Apple___Apple_scab": {
        "name": "Apple Scab",
        "affectedCrop": "Apple",
        "severity": "medium",
        "description": "A fungal disease causing dark, scabby lesions on apple leaves and fruit.",
        "symptoms": [
            "Olive-green to black velvety spots on leaves",
            "Scabby, corky lesions on fruit",
            "Premature leaf drop"
        ],
        "treatment": [
            "Apply fungicides containing captan or myclobutanil",
            "Remove and destroy fallen infected leaves"
        ],
        "prevention": [
            "Plant scab-resistant apple varieties",
            "Ensure good air circulation by pruning",
            "Avoid overhead irrigation"
        ],
    },
    "Apple___Black_rot": {
        "name": "Black Rot",
        "affectedCrop": "Apple",
        "severity": "high",
        "description": "A fungal disease that causes leaf spots, fruit rot, and cankers on branches.",
        "symptoms": [
            "Purple-bordered leaf spots",
            "Rotten, mummified fruit",
            "Sunken bark cankers"
        ],
        "treatment": [
            "Prune out dead or cankered wood",
            "Apply fungicide sprays during the growing season"
        ],
        "prevention": [
            "Remove mummified fruit from trees and ground",
            "Maintain tree vigor with proper fertilization",
            "Practice good sanitation in the orchard"
        ],
    },
    "Apple___Cedar_apple_rust": {
        "name": "Cedar Apple Rust",
        "affectedCrop": "Apple",
        "severity": "medium",
        "description": "A fungal disease requiring both apple and cedar trees to complete its life cycle.",
        "symptoms": [
            "Bright orange-yellow spots on leaves",
            "Tube-like structures on the underside of leaves",
            "Premature defoliation"
        ],
        "treatment": [
            "Apply fungicides at early bloom stage",
            "Remove nearby cedar/juniper trees if possible"
        ],
        "prevention": [
            "Plant rust-resistant apple varieties",
            "Maintain distance from cedar trees",
            "Monitor and treat early in the season"
        ],
    },
    "Apple___healthy": {
        "name": "Healthy",
        "affectedCrop": "Apple",
        "severity": "low",
        "description": "The apple leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain good watering and fertilization practices"
        ],
    },
    "Blueberry___healthy": {
        "name": "Healthy",
        "affectedCrop": "Blueberry",
        "severity": "low",
        "description": "The blueberry leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain proper soil pH and drainage"
        ],
    },
    "Cherry_(including_sour)___Powdery_mildew": {
        "name": "Powdery Mildew",
        "affectedCrop": "Cherry",
        "severity": "medium",
        "description": "A fungal disease producing white powdery growth on leaves and shoots.",
        "symptoms": [
            "White powdery coating on leaves and shoots",
            "Leaf curling and distortion",
            "Stunted shoot growth"
        ],
        "treatment": [
            "Apply sulfur-based or systemic fungicides",
            "Prune affected shoots"
        ],
        "prevention": [
            "Improve air circulation through pruning",
            "Avoid excess nitrogen fertilization",
            "Plant resistant varieties"
        ],
    },
    "Cherry_(including_sour)___healthy": {
        "name": "Healthy",
        "affectedCrop": "Cherry",
        "severity": "low",
        "description": "The cherry leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain good orchard hygiene"
        ],
    },
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "name": "Gray Leaf Spot",
        "affectedCrop": "Corn",
        "severity": "medium",
        "description": "A fungal disease causing rectangular gray-to-tan lesions on corn leaves.",
        "symptoms": [
            "Long rectangular gray/tan lesions parallel to leaf veins",
            "Lesions may merge causing large dead areas",
            "Reduced photosynthetic area"
        ],
        "treatment": [
            "Apply foliar fungicides at early disease onset",
            "Remove heavily infected residue after harvest"
        ],
        "prevention": [
            "Practice crop rotation with non-host crops",
            "Use resistant hybrids",
            "Manage crop residue through tillage"
        ],
    },
    "Corn_(maize)___Common_rust_": {
        "name": "Common Rust",
        "affectedCrop": "Corn",
        "severity": "medium",
        "description": "A fungal disease producing small reddish-brown pustules on corn leaves.",
        "symptoms": [
            "Small, oval, reddish-brown pustules on both leaf surfaces",
            "Pustules turn brownish-black with age",
            "Yellowing of surrounding tissue"
        ],
        "treatment": [
            "Apply fungicides if infection is severe and early in season",
            "Monitor susceptible hybrids closely"
        ],
        "prevention": [
            "Plant resistant hybrids",
            "Avoid late planting in high-risk regions",
            "Maintain balanced crop nutrition"
        ],
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "name": "Northern Leaf Blight",
        "affectedCrop": "Corn",
        "severity": "high",
        "description": "A fungal disease causing long, cigar-shaped gray-green lesions on corn leaves.",
        "symptoms": [
            "Long, elliptical, gray-green to tan lesions",
            "Lesions can span several inches",
            "Severe infections lead to significant leaf blighting"
        ],
        "treatment": [
            "Apply foliar fungicides at first sign of disease",
            "Time fungicide application before tasseling for best results"
        ],
        "prevention": [
            "Use resistant hybrids",
            "Rotate crops to reduce pathogen carryover",
            "Till under infected crop residue"
        ],
    },
    "Corn_(maize)___healthy": {
        "name": "Healthy",
        "affectedCrop": "Corn",
        "severity": "low",
        "description": "The corn leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain proper crop spacing and nutrition"
        ],
    },
    "Grape___Black_rot": {
        "name": "Black Rot",
        "affectedCrop": "Grape",
        "severity": "high",
        "description": "A fungal disease causing dark lesions on leaves and rotting of fruit clusters.",
        "symptoms": [
            "Small brown circular spots on leaves with dark margins",
            "Fruit turns into hard black mummified berries",
            "Lesions on shoots and tendrils"
        ],
        "treatment": [
            "Apply fungicides starting early in the growing season",
            "Remove and destroy mummified berries"
        ],
        "prevention": [
            "Prune for good canopy airflow",
            "Remove infected plant debris",
            "Apply protective fungicide sprays before rain events"
        ],
    },
    "Grape___Esca_(Black_Measles)": {
        "name": "Esca (Black Measles)",
        "affectedCrop": "Grape",
        "severity": "high",
        "description": "A fungal trunk disease causing tiger-stripe leaf patterns and berry spotting.",
        "symptoms": [
            "Tiger-stripe pattern of discoloration between leaf veins",
            "Dark spots on berries (black measles)",
            "Wood decay inside trunk and branches"
        ],
        "treatment": [
            "Prune out and destroy infected wood",
            "Apply wound protectants after pruning"
        ],
        "prevention": [
            "Avoid pruning during wet weather",
            "Disinfect pruning tools between cuts",
            "Maintain vine health to reduce stress"
        ],
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "name": "Leaf Blight (Isariopsis Leaf Spot)",
        "affectedCrop": "Grape",
        "severity": "medium",
        "description": "A fungal disease causing brown angular spots on grape leaves.",
        "symptoms": [
            "Dark brown angular spots on leaves",
            "Spots may have yellow halos",
            "Premature leaf drop in severe cases"
        ],
        "treatment": [
            "Apply copper-based or systemic fungicides",
            "Remove heavily infected leaves"
        ],
        "prevention": [
            "Improve canopy ventilation through pruning",
            "Avoid overhead irrigation",
            "Practice field sanitation"
        ],
    },
    "Grape___healthy": {
        "name": "Healthy",
        "affectedCrop": "Grape",
        "severity": "low",
        "description": "The grape leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain proper canopy management"
        ],
    },
    "Orange___Haunglongbing_(Citrus_greening)": {
        "name": "Citrus Greening (Huanglongbing)",
        "affectedCrop": "Orange",
        "severity": "high",
        "description": "A serious bacterial disease spread by psyllid insects, causing tree decline.",
        "symptoms": [
            "Blotchy mottling / yellowing of leaves",
            "Lopsided, bitter, green fruit",
            "Twig dieback and tree decline"
        ],
        "treatment": [
            "Remove and destroy infected trees to prevent spread",
            "Control psyllid populations with insecticides"
        ],
        "prevention": [
            "Use certified disease-free planting material",
            "Regularly monitor and control psyllid vectors",
            "Remove infected trees promptly"
        ],
    },
    "Peach___Bacterial_spot": {
        "name": "Bacterial Spot",
        "affectedCrop": "Peach",
        "severity": "medium",
        "description": "A bacterial disease causing dark spots on leaves and lesions on fruit.",
        "symptoms": [
            "Small, dark, water-soaked spots on leaves",
            "Spots may merge and cause leaf tearing",
            "Sunken lesions on fruit surface"
        ],
        "treatment": [
            "Apply copper-based bactericides during dormancy",
            "Avoid working in wet orchards to limit spread"
        ],
        "prevention": [
            "Plant resistant peach varieties",
            "Avoid overhead irrigation",
            "Provide adequate tree spacing for airflow"
        ],
    },
    "Peach___healthy": {
        "name": "Healthy",
        "affectedCrop": "Peach",
        "severity": "low",
        "description": "The peach leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain good orchard sanitation"
        ],
    },
    "Pepper,_bell___Bacterial_spot": {
        "name": "Bacterial Spot",
        "affectedCrop": "Bell Pepper",
        "severity": "medium",
        "description": "A bacterial disease causing dark lesions on leaves and fruit of pepper plants.",
        "symptoms": [
            "Small, water-soaked spots that turn dark brown",
            "Spots may have yellow halos",
            "Raised, scabby lesions on fruit"
        ],
        "treatment": [
            "Apply copper-based bactericides",
            "Remove and destroy infected plant debris"
        ],
        "prevention": [
            "Use disease-free seed and transplants",
            "Avoid overhead watering",
            "Rotate crops with non-host plants"
        ],
    },
    "Pepper,_bell___healthy": {
        "name": "Healthy",
        "affectedCrop": "Bell Pepper",
        "severity": "low",
        "description": "The pepper leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain consistent watering schedule"
        ],
    },
    "Potato___Early_blight": {
        "name": "Early Blight",
        "affectedCrop": "Potato",
        "severity": "medium",
        "description": "A fungal disease causing dark concentric ring spots on potato leaves.",
        "symptoms": [
            "Dark brown spots with concentric rings (target-like pattern)",
            "Yellowing of tissue around lesions",
            "Premature leaf drop starting from lower leaves"
        ],
        "treatment": [
            "Apply fungicides containing chlorothalonil or mancozeb",
            "Remove and destroy severely infected leaves"
        ],
        "prevention": [
            "Practice crop rotation",
            "Avoid overhead irrigation late in the day",
            "Ensure adequate plant nutrition, especially nitrogen"
        ],
    },
    "Potato___Late_blight": {
        "name": "Late Blight",
        "affectedCrop": "Potato",
        "severity": "high",
        "description": "A highly destructive fungal-like (oomycete) disease that can rapidly destroy potato crops.",
        "symptoms": [
            "Water-soaked, pale to dark green lesions on leaves",
            "White fuzzy growth on the underside of leaves in humid conditions",
            "Rapid blackening and collapse of foliage"
        ],
        "treatment": [
            "Apply fungicides containing chlorothalonil, mancozeb, or copper",
            "Remove and destroy infected plants immediately"
        ],
        "prevention": [
            "Plant certified disease-free seed potatoes",
            "Avoid excess soil moisture and improve drainage",
            "Monitor weather for high-risk humid/cool conditions"
        ],
    },
    "Potato___healthy": {
        "name": "Healthy",
        "affectedCrop": "Potato",
        "severity": "low",
        "description": "The potato leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain proper irrigation and fertilization"
        ],
    },
    "Raspberry___healthy": {
        "name": "Healthy",
        "affectedCrop": "Raspberry",
        "severity": "low",
        "description": "The raspberry leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain good plant spacing for airflow"
        ],
    },
    "Soybean___healthy": {
        "name": "Healthy",
        "affectedCrop": "Soybean",
        "severity": "low",
        "description": "The soybean leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain crop rotation practices"
        ],
    },
    "Squash___Powdery_mildew": {
        "name": "Powdery Mildew",
        "affectedCrop": "Squash",
        "severity": "medium",
        "description": "A fungal disease producing white powdery patches on squash leaves.",
        "symptoms": [
            "White powdery spots on leaves and stems",
            "Leaves may yellow and become brittle",
            "Reduced fruit yield and quality"
        ],
        "treatment": [
            "Apply sulfur or potassium bicarbonate-based fungicides",
            "Remove heavily infected leaves"
        ],
        "prevention": [
            "Space plants for good air circulation",
            "Water at the base of plants, not overhead",
            "Plant resistant varieties"
        ],
    },
    "Strawberry___Leaf_scorch": {
        "name": "Leaf Scorch",
        "affectedCrop": "Strawberry",
        "severity": "medium",
        "description": "A fungal disease causing purplish spots and scorched-looking leaves.",
        "symptoms": [
            "Small purple spots that enlarge and merge",
            "Leaves appear scorched with reddish-purple blotches",
            "Reduced plant vigor and yield"
        ],
        "treatment": [
            "Apply fungicides labeled for leaf scorch",
            "Remove and destroy infected leaves after harvest"
        ],
        "prevention": [
            "Use disease-free transplants",
            "Avoid overhead irrigation",
            "Renovate beds annually to remove old infected foliage"
        ],
    },
    "Strawberry___healthy": {
        "name": "Healthy",
        "affectedCrop": "Strawberry",
        "severity": "low",
        "description": "The strawberry leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain proper bed sanitation"
        ],
    },
    "Tomato___Bacterial_spot": {
        "name": "Bacterial Spot",
        "affectedCrop": "Tomato",
        "severity": "medium",
        "description": "A bacterial disease causing small dark lesions on tomato leaves and fruit.",
        "symptoms": [
            "Small, dark, greasy-looking spots on leaves",
            "Spots may have yellow halos",
            "Raised scabby spots on fruit"
        ],
        "treatment": [
            "Apply copper-based bactericides",
            "Remove and destroy infected plant material"
        ],
        "prevention": [
            "Use certified disease-free seeds/transplants",
            "Avoid working with wet plants",
            "Rotate crops with non-solanaceous plants"
        ],
    },
    "Tomato___Early_blight": {
        "name": "Early Blight",
        "affectedCrop": "Tomato",
        "severity": "medium",
        "description": "Fungal disease affecting tomato leaves, causing dark concentric-ring spots.",
        "symptoms": [
            "Dark spots on leaves",
            "Yellowing around lesions",
            "Concentric ring pattern within spots"
        ],
        "treatment": [
            "Apply Mancozeb spray",
            "Remove infected leaves"
        ],
        "prevention": [
            "Avoid overhead watering",
            "Use crop rotation"
        ],
    },
    "Tomato___Late_blight": {
        "name": "Late Blight",
        "affectedCrop": "Tomato",
        "severity": "high",
        "description": "A fast-spreading, highly destructive disease that can destroy tomato crops within days.",
        "symptoms": [
            "Large, irregular, water-soaked greenish-black spots on leaves",
            "White fungal growth on underside of leaves in humid weather",
            "Brown lesions on stems and fruit"
        ],
        "treatment": [
            "Apply fungicides containing chlorothalonil or copper immediately",
            "Remove and destroy infected plants to prevent spread"
        ],
        "prevention": [
            "Avoid overhead irrigation and excess humidity",
            "Provide good air circulation between plants",
            "Use resistant tomato varieties"
        ],
    },
    "Tomato___Leaf_Mold": {
        "name": "Leaf Mold",
        "affectedCrop": "Tomato",
        "severity": "medium",
        "description": "A fungal disease common in greenhouse tomatoes, causing yellow leaf spots and mold growth.",
        "symptoms": [
            "Pale yellow spots on upper leaf surface",
            "Olive-green to grayish mold on leaf undersides",
            "Leaves curl, wither, and drop"
        ],
        "treatment": [
            "Apply fungicides labeled for leaf mold",
            "Improve ventilation to reduce humidity"
        ],
        "prevention": [
            "Reduce greenhouse humidity below 85%",
            "Space plants for good air circulation",
            "Use resistant varieties"
        ],
    },
    "Tomato___Septoria_leaf_spot": {
        "name": "Septoria Leaf Spot",
        "affectedCrop": "Tomato",
        "severity": "medium",
        "description": "A fungal disease causing numerous small circular spots on tomato leaves.",
        "symptoms": [
            "Small circular spots with dark borders and light gray centers",
            "Tiny black specks (fungal fruiting bodies) within spots",
            "Severe leaf yellowing and drop"
        ],
        "treatment": [
            "Apply fungicides containing chlorothalonil or copper",
            "Remove infected lower leaves promptly"
        ],
        "prevention": [
            "Avoid overhead watering",
            "Mulch around plants to reduce soil splash",
            "Rotate crops each season"
        ],
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "name": "Two-Spotted Spider Mite Infestation",
        "affectedCrop": "Tomato",
        "severity": "medium",
        "description": "A pest infestation causing stippling and webbing on tomato leaves.",
        "symptoms": [
            "Tiny yellow/white speckling (stippling) on leaves",
            "Fine webbing on the underside of leaves",
            "Leaves turn bronze/yellow and dry out"
        ],
        "treatment": [
            "Apply miticides or insecticidal soap",
            "Increase humidity and wash plants with water spray"
        ],
        "prevention": [
            "Regularly inspect plants for early signs of mites",
            "Avoid drought stress on plants",
            "Encourage natural predators like ladybugs"
        ],
    },
    "Tomato___Target_Spot": {
        "name": "Target Spot",
        "affectedCrop": "Tomato",
        "severity": "medium",
        "description": "A fungal disease producing target-like concentric ring lesions on tomato leaves and fruit.",
        "symptoms": [
            "Brown lesions with concentric rings (target pattern)",
            "Lesions can occur on leaves, stems, and fruit",
            "Severe defoliation in advanced stages"
        ],
        "treatment": [
            "Apply fungicides containing azoxystrobin or chlorothalonil",
            "Remove and destroy infected leaves and debris"
        ],
        "prevention": [
            "Improve air circulation through proper spacing",
            "Avoid leaf wetness by watering at the base",
            "Practice field sanitation and crop rotation"
        ],
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "name": "Tomato Yellow Leaf Curl Virus",
        "affectedCrop": "Tomato",
        "severity": "high",
        "description": "A viral disease transmitted by whiteflies, causing severe stunting and yield loss.",
        "symptoms": [
            "Upward curling and yellowing of leaves",
            "Severely stunted plant growth",
            "Reduced flowering and fruit set"
        ],
        "treatment": [
            "Remove and destroy infected plants to prevent spread",
            "Control whitefly populations with insecticides"
        ],
        "prevention": [
            "Use virus-resistant tomato varieties",
            "Use reflective mulches and insect netting",
            "Monitor and manage whitefly populations early"
        ],
    },
    "Tomato___Tomato_mosaic_virus": {
        "name": "Tomato Mosaic Virus",
        "affectedCrop": "Tomato",
        "severity": "high",
        "description": "A viral disease causing mottled leaves and reduced fruit quality.",
        "symptoms": [
            "Mottled light and dark green pattern on leaves",
            "Leaf curling, distortion, and stunted growth",
            "Internal browning of fruit in severe cases"
        ],
        "treatment": [
            "Remove and destroy infected plants",
            "Disinfect tools and hands after handling infected plants"
        ],
        "prevention": [
            "Use certified virus-free seeds and transplants",
            "Avoid tobacco use near plants (can carry related viruses)",
            "Practice strict field sanitation"
        ],
    },
    "Tomato___healthy": {
        "name": "Healthy",
        "affectedCrop": "Tomato",
        "severity": "low",
        "description": "The tomato leaf appears healthy with no visible signs of disease.",
        "symptoms": ["No visible symptoms - leaf appears normal"],
        "treatment": ["No treatment necessary"],
        "prevention": [
            "Continue regular monitoring",
            "Maintain consistent watering and fertilization"
        ],
    },
}


# Fallback info used if a predicted class is not found in DISEASE_INFO
DEFAULT_UNKNOWN_INFO: Dict[str, Any] = {
    "name": "Unknown Condition",
    "affectedCrop": "Unknown",
    "severity": "medium",
    "description": "The model returned a class that is not recognized in the disease database.",
    "symptoms": ["Unable to determine specific symptoms"],
    "treatment": ["Consult a local agricultural expert for accurate diagnosis"],
    "prevention": ["Maintain general crop hygiene and monitoring practices"],
}


def get_disease_info(class_name: str) -> Dict[str, Any]:
    """
    Look up detailed disease information for a given model output class name.
    Falls back to DEFAULT_UNKNOWN_INFO if the class is not recognized.
    """
    return DISEASE_INFO.get(class_name, DEFAULT_UNKNOWN_INFO)