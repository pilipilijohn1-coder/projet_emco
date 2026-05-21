function toggleMenu() {

    const menu = document.getElementById("menu");

    menu.classList.toggle("open");
}

/* REALISATIONS */

let currentService = "";
let currentImages = [];
let currentIndex = 0;

function showImages(serviceId){

    const groups =
    document.querySelectorAll('.image-group');

    groups.forEach(group => {
        group.style.display = 'none';
    });

    const target =
    document.getElementById(serviceId);

    if(target){
        target.style.display = 'flex';
    }

}

function openLightbox(img, service){

    currentService = service;

    const group =
    img.closest('.image-group');

    currentImages =
    Array.from(group.querySelectorAll('img'));

    currentIndex =
    currentImages.indexOf(img);

    updateLightbox();

    document.getElementById("lightbox")
    .style.display = "flex";

}

function updateLightbox(){

    const img =
    currentImages[currentIndex];

    document.getElementById("lightbox-img")
    .src = img.src;

    document.getElementById("lightbox-service")
    .textContent = currentService;

}

function closeLightbox(){

    document.getElementById("lightbox")
    .style.display = "none";

}

function nextImage(){

    currentIndex =
    (currentIndex + 1)
    % currentImages.length;

    updateLightbox();

}

function prevImage(){

    currentIndex =
    (currentIndex - 1 + currentImages.length)
    % currentImages.length;

    updateLightbox();

}

window.onload = () => {

    showImages('cloisonnement');

};



let currentIndex = 0;

const galleryImages = Array.from(
    document.querySelectorAll(
        '.gallery-item img'
    )
);


function openLightbox(
    imageUrl,
    index
){

    currentIndex = index;

    document.getElementById(
        'lightbox'
    ).style.display = 'flex';

    document.getElementById(
        'lightbox-img'
    ).src = imageUrl;
}


function closeLightbox(){

    document.getElementById(
        'lightbox'
    ).style.display = 'none';
}


function changeImage(direction){

    currentIndex += direction;

    if(currentIndex < 0){

        currentIndex =
            galleryImages.length - 1;
    }

    if(
        currentIndex >= galleryImages.length
    ){

        currentIndex = 0;
    }

    document.getElementById(
        'lightbox-img'
    ).src =
        galleryImages[currentIndex].src;
}


/* FILTERS */

const filterButtons =
    document.querySelectorAll(
        '.filter-btn'
    );

const galleryItems =
    document.querySelectorAll(
        '.gallery-item'
    );


filterButtons.forEach(button => {

    button.addEventListener(
        'click',
        () => {

            filterButtons.forEach(
                btn => btn.classList.remove(
                    'active'
                )
            );

            button.classList.add(
                'active'
            );

            const filter =
                button.dataset.filter;

            galleryItems.forEach(item => {

                if(
                    filter === 'all'
                ){

                    item.style.display =
                        'block';
                }

                else if(
                    item.dataset.services.includes(
                        filter
                    )
                ){

                    item.style.display =
                        'block';
                }

                else{

                    item.style.display =
                        'none';
                }

            });

        }
    );

});


const dropZone =
document.getElementById('dropZone');

const input =
document.getElementById('imagesInput');

const browseBtn =
document.getElementById('browseBtn');

const previewContainer =
document.getElementById(
    'previewContainer'
);

browseBtn.addEventListener(
    'click',
    () => input.click()
);

dropZone.addEventListener(
    'dragover',
    (e) => {

        e.preventDefault();

        dropZone.style.background =
        '#e0ffff';
    }
);

dropZone.addEventListener(
    'dragleave',
    () => {

        dropZone.style.background =
        'transparent';
    }
);

dropZone.addEventListener(
    'drop',
    (e) => {

        e.preventDefault();

        input.files = e.dataTransfer.files;

        showPreview(input.files);
    }
);

input.addEventListener(
    'change',
    () => {

        showPreview(input.files);
    }
);

function showPreview(files){

    previewContainer.innerHTML = '';

    [...files].forEach(file => {

        const reader =
        new FileReader();

        reader.onload = function(e){

            const img =
            document.createElement('img');

            img.src = e.target.result;

            previewContainer.appendChild(img);
        }

        reader.readAsDataURL(file);
    });
}

function openLightbox(img){

    const lightbox =
    document.getElementById('lightbox');

    const lightboxImg =
    document.getElementById('lightbox-img');

    lightbox.style.display = 'flex';

    lightboxImg.src = img.src;
}

function closeLightbox(){

    document.getElementById(
        'lightbox'
    ).style.display = 'none';
}


