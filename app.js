/* ==========================================================================
   SUPER ASIAN WOK - Premium Application Script
   ========================================================================== */

document.addEventListener("DOMContentLoaded", () => {
    const loader = document.getElementById("loader");
    window.addEventListener("load", () => {
        setTimeout(() => {
            loader.classList.add("fade-out");
        }, 800);
    });

    const MENU_DATA = [
        // ======================================================================
        // SIGNATURES (3 premium items — keep images and descriptions)
        // ======================================================================
        {
            id: "wagyu-truffle-rice",
            name: "Miyazaki Wagyu & Shaved Black Truffle Fried Rice",
            description: "Crafted with Japanese Miyazaki A5 Wagyu cubes, hand-shaved black winter truffles, organic egg, and premium double-polished Jasmine rice tossed at high-fire heat.",
            price: 48.00,
            largePrice: null,
            category: "signatures",
            image: "assets/wagyu_truffle_fried_rice.jpg"
        },
        {
            id: "dragons-breath-lobster",
            name: "Dragon's Breath Flame Wok Lobster",
            description: "Live cold-water Maine lobster medallions flash-crisped in a high-fire seasoned iron wok with charred bird's eye chili, local scallions, garlic shoots, and premium black bean absolute.",
            price: 64.00,
            largePrice: null,
            category: "signatures",
            image: "assets/dragon_breath_lobster.jpg"
        },
        {
            id: "gold-leaf-har-gow",
            name: "Imperial Translucent Gold Leaf Har Gow",
            description: "Premium crystal shrimp dumplings wrapped in delicate wheat starch skins, steamed in a seasoned bamboo basket, and embellished with organic edible 24-karat gold flakes.",
            price: 24.00,
            largePrice: null,
            category: "signatures",
            image: "assets/gold_leaf_har_gow.jpg"
        },

        // ======================================================================
        // APPETIZERS
        // ======================================================================
        { id: "roti-canai", name: "Roti Canai", price: 6.00, largePrice: null, category: "appetizers", image: "assets/roti_canai_1785969377008.jpg", menuNumber: 1 },
        { id: "satay-chicken", name: "Satay Chicken", price: 6.00, largePrice: null, category: "appetizers", image: "assets/satay_chicken_1785969388897.jpg", menuNumber: 2 },
        { id: "satay-tofu", name: "Satay Tofu", price: 6.00, largePrice: null, category: "appetizers", image: "assets/satay_tofu_1785973208034.jpg", menuNumber: 3 },
        { id: "cheesesteak-spring-roll", name: "Cheesesteak Spring Roll", price: 6.00, largePrice: null, category: "appetizers", image: "assets/cheesesteak_spring_roll_1785973218562.jpg", menuNumber: 4 },
        { id: "satay-combination", name: "Satay Combination", price: 9.00, largePrice: null, category: "appetizers", image: "assets/satay_combination_1786025883006.jpg", menuNumber: 5 },
        { id: "crispy-wonton", name: "Crispy Wonton", price: 9.00, largePrice: null, category: "appetizers", image: "assets/crispy_wonton_1786025892503.jpg", menuNumber: 6 },
        { id: "salt-pepper-wings", name: "Salt & Pepper Wings", price: 10.00, largePrice: null, category: "appetizers", image: "assets/salt_pepper_wings_1785973230431.jpg", menuNumber: 7 },
        { id: "crispy-calamari", name: "Crispy Calamari", price: 10.00, largePrice: null, category: "appetizers", image: "assets/crispy_calamari_1785973241637.jpg", menuNumber: 8 },
        { id: "wings-fried-rice-platter", name: "Wings & Fried Rice Platter", price: 12.00, largePrice: null, category: "appetizers", image: "assets/wings_fried_rice.jpg", menuNumber: 9 },
        { id: "thai-beef-tacos", name: "Thai Beef Tacos (2)", price: 12.00, largePrice: null, category: "appetizers", image: "assets/thai_beef_tacos.jpg", menuNumber: 10 },

        // ======================================================================
        // SALADS
        // ======================================================================
        { id: "beef-salad", name: "Beef Salad", price: 10.00, largePrice: null, category: "salads", image: "assets/beef_salad.jpg", menuNumber: 1 },
        { id: "mango-salad", name: "Mango Salad", price: 10.00, largePrice: null, category: "salads", image: "assets/mango_salad_1785969462039.jpg", menuNumber: 2 },
        { id: "crispy-shrimp-salad", name: "Crispy Shrimp Salad", price: 10.00, largePrice: null, category: "salads", image: "assets/crispy_shrimp_salad.jpg", menuNumber: 3 },

        // ======================================================================
        // SOUPS
        // ======================================================================
        { id: "wonton-soup", name: "Wonton Soup", price: 4.50, largePrice: 9.00, category: "soup", image: "assets/wonton_soup_1785969450031.jpg", menuNumber: 1 },
        { id: "hot-sour-soup", name: "Hot & Sour Soup", price: 4.50, largePrice: 9.00, category: "soup", image: "assets/hot_sour_soup_1786025937372.jpg", menuNumber: 2 },

        // ======================================================================
        // FRIED RICE
        // ======================================================================
        { id: "malaysian-fried-rice", name: "Malaysian Fried Rice", price: 10.00, largePrice: null, category: "fried-rice", image: "assets/malaysian_fried_rice.jpg", menuNumber: 1 },
        { id: "vegetable-fried-rice", name: "Vegetable Fried Rice", price: 10.00, largePrice: null, category: "fried-rice", image: "assets/vegetable_fried_rice.jpg", menuNumber: 2 },
        { id: "shrimp-fried-rice", name: "Shrimp Fried Rice", price: 11.00, largePrice: null, category: "fried-rice", image: "assets/shrimp_fried_rice.jpg", menuNumber: 3 },
        { id: "basil-fried-rice", name: "Basil Fried Rice", price: 11.00, largePrice: null, category: "fried-rice", image: "assets/basil_fried_rice.jpg", menuNumber: 4 },
        { id: "pineapple-fried-rice", name: "Pineapple Fried Rice", price: 12.00, largePrice: null, category: "fried-rice", image: "assets/pineapple_fried_rice_1786025903687.jpg", menuNumber: 5 },
        { id: "xo-fried-rice", name: "X.O. Fried Rice", price: 12.00, largePrice: null, category: "fried-rice", image: "assets/xo_fried_rice.jpg", menuNumber: 6 },

        // ======================================================================
        // FRIED NOODLES
        // ======================================================================
        { id: "pad-thai", name: "Pad Thai", price: 12.00, largePrice: null, category: "fried-noodles", image: "assets/pad_thai_1785969400915.jpg", menuNumber: 1 },
        { id: "char-kway-teow", name: "Char Kway Teow", price: 12.00, largePrice: null, category: "fried-noodles", image: "assets/char_kway_teow_1786025916130.jpg", menuNumber: 2 },
        { id: "pad-see-ew", name: "Pad See Ew", price: 12.00, largePrice: null, category: "fried-noodles", image: "assets/pad_see_ew.jpg", menuNumber: 3 },
        { id: "beef-chow-fun", name: "Beef Chow Fun", price: 12.00, largePrice: null, category: "fried-noodles", image: "assets/beef_chow_fun.jpg", menuNumber: 4 },
        { id: "mee-siam", name: "Mee Siam", price: 12.00, largePrice: null, category: "fried-noodles", image: "assets/mee_siam.jpg", menuNumber: 5 },
        { id: "singapore-fried-noodles", name: "Singapore Fried Noodles", price: 12.00, largePrice: null, category: "fried-noodles", image: "assets/singapore_noodles.jpg", menuNumber: 6 },
        { id: "lo-mein", name: "Lo Mein", price: 12.00, largePrice: null, category: "fried-noodles", image: "assets/lo_mein.jpg", menuNumber: 7 },

        // ======================================================================
        // ENTREES
        // ======================================================================
        { id: "pepper-steak", name: "Pepper Steak (Chicken or Beef)", price: null, largePrice: null, category: "entrees", image: "assets/pepper_steak.jpg", menuNumber: 1 },
        { id: "thai-basil-entree", name: "Thai Basil (Chicken or Beef)", price: null, largePrice: null, category: "entrees", image: "assets/thai_basil_entree.jpg", menuNumber: 2 },
        { id: "mango-entree", name: "Mango (Chicken or Beef)", price: null, largePrice: null, category: "entrees", image: "assets/mango_entree.jpg", menuNumber: 3 },
        { id: "general-tsos-chicken", name: "General Tso's Chicken", price: null, largePrice: null, category: "entrees", image: "assets/general_tsos_chicken_1785969438493.jpg", menuNumber: 4 },
        { id: "egg-foo-young", name: "Egg Foo Young", price: null, largePrice: null, category: "entrees", image: "assets/egg_foo_young.jpg", menuNumber: 5 },
        { id: "stir-fried-broccoli", name: "Stir-Fried Broccoli", price: null, largePrice: null, category: "entrees", image: "assets/stir_fried_broccoli.jpg", menuNumber: 6 },
        { id: "black-bean-garlic-sauce", name: "Black Bean Garlic Sauce", price: null, largePrice: null, category: "entrees", image: "assets/black_bean_garlic.jpg", menuNumber: 7 },
        { id: "beef-rendang", name: "Beef Rendang", price: null, largePrice: null, category: "entrees", image: "assets/beef_rendang_1785969412286.jpg", menuNumber: 8 },
        { id: "sizzling-triple-delight", name: "Sizzling Triple Delight", price: null, largePrice: null, category: "entrees", image: "assets/sizzling_triple_delight.jpg", menuNumber: 9 },
        { id: "kung-pao", name: "Kung Pao Chicken or Beef", price: null, largePrice: null, category: "entrees", image: "assets/kung_pao.jpg", menuNumber: 10 },
        { id: "thai-curry", name: "Thai Curry (Chicken, Beef or Shrimp)", price: null, largePrice: null, category: "entrees", image: "assets/thai_curry_1786025926378.jpg", menuNumber: 11 },
        { id: "sweet-sour-branzino", name: "Sweet & Sour Branzino (Fillet)", price: null, largePrice: null, category: "entrees", image: "assets/sweet_sour_branzino.jpg", menuNumber: 12 },
        { id: "pineapple-black-bean-garlic", name: "Pineapple Black Bean Garlic Sauce", price: null, largePrice: null, category: "entrees", image: "assets/pineapple_black_bean.jpg", menuNumber: 13 },
        { id: "homemade-tofu-garlic-sauce", name: "Homemade Tofu Garlic Sauce", price: null, largePrice: null, category: "entrees", image: "assets/tofu_garlic_sauce.jpg", menuNumber: 14 },

        // ======================================================================
        // DESSERTS
        // ======================================================================
        { id: "roti-banana", name: "Roti Banana (Plain or with Ice Cream)", price: 5.00, largePrice: 6.50, category: "desserts", image: "assets/roti_banana_1785969474146.jpg", menuNumber: 1 },
        { id: "fried-banana", name: "Fried Banana", price: 5.00, largePrice: 6.50, category: "desserts", image: "assets/fried_banana.jpg", menuNumber: 2 },
        { id: "peanut-pancake", name: "Peanut Pancake", price: 5.00, largePrice: 6.50, category: "desserts", image: "assets/peanut_pancake.jpg", menuNumber: 3 },
        { id: "fried-ice-cream", name: "Fried Ice Cream", price: 6.00, largePrice: null, category: "desserts", image: "assets/fried_ice_cream_1786025948369.jpg", menuNumber: 4 },
        { id: "bassetts-ice-cream", name: "Bassetts Ice Cream", price: 6.00, largePrice: null, category: "desserts", image: "assets/bassetts_ice_cream.jpg", menuNumber: 5 },

        // ======================================================================
        // DRINKS
        // ======================================================================
        { id: "soda", name: "Soda", price: 2.00, largePrice: null, category: "drinks", image: "assets/soda.jpg", menuNumber: 1 },
        { id: "water", name: "Water", price: 1.00, largePrice: null, category: "drinks", image: "assets/water.jpg", menuNumber: 2 },
        { id: "thai-iced-tea", name: "Thai Iced Tea", price: 4.75, largePrice: null, category: "drinks", image: "assets/thai_iced_tea_1785969425353.jpg", menuNumber: 3 },
        { id: "milk-tea", name: "Milk Tea", price: 4.75, largePrice: null, category: "drinks", image: "assets/boba_milk_tea_1786025962832.jpg", menuNumber: 4 },
        { id: "malaysian-iced-coffee", name: "Malaysian Iced Coffee", price: 4.75, largePrice: null, category: "drinks", image: "assets/malaysian_coffee.jpg", menuNumber: 5 },
        { id: "watermelon-juice", name: "Watermelon Juice (Seasonal)", price: 4.75, largePrice: null, category: "drinks", image: "assets/watermelon_juice.jpg", menuNumber: 6 },
        { id: "lemonade", name: "Lemonade", price: 4.75, largePrice: null, category: "drinks", image: "assets/lemonade.jpg", menuNumber: 7 },
        { id: "iced-tea-lemonade", name: "Iced Tea Lemonade", price: 4.75, largePrice: null, category: "drinks", image: "assets/iced_tea_lemonade.jpg", menuNumber: 8 }
    ];

    let cart = [];
    let filterGen = 0;

    const menuGrid = document.getElementById("menu-grid");
    const categoryFilters = document.getElementById("category-filters");
    const cartTrigger = document.getElementById("cart-trigger");
    const cartCount = document.getElementById("cart-count");
    const cartOverlay = document.getElementById("cart-overlay");
    const cartDrawer = document.getElementById("cart-drawer");
    const closeCart = document.getElementById("close-cart");
    const cartItemsContainer = document.getElementById("cart-items-container");
    const cartTotal = document.getElementById("cart-total");
    const checkoutBtn = document.getElementById("checkout-btn");

    const CATEGORY_GRADIENTS = {
        "appetizers": "placeholder--appetizers",
        "salads": "placeholder--salads",
        "soup": "placeholder--soup",
        "fried-rice": "placeholder--rice",
        "fried-noodles": "placeholder--noodles",
        "entrees": "placeholder--entrees",
        "desserts": "placeholder--desserts",
        "drinks": "placeholder--drinks",
        "signatures": ""
    };

    function formatCategoryName(category) {
        return category.replace(/-/g, " ");
    }

    function formatPrice(item) {
        if (item.price === null) {
            return ' <span class="card-price-null">Comes with Rice</span>';
        }
        if (item.largePrice) {
            return ` <span class="card-price">$${item.price.toFixed(2)} <small>/${item.largePrice.toFixed(2)}</small></span>`;
        }
        return ` <span class="card-price">$${item.price.toFixed(2)}</span>`;
    }

    function renderMenu(items) {
        menuGrid.innerHTML = "";

        if (items.length === 0) {
            menuGrid.innerHTML = '<p class="empty-cart-msg" style="grid-column:1/-1;text-align:center;padding:4rem 0;">No items in this category.</p>';
            return;
        }

        items.forEach((item, index) => {
            const card = document.createElement("article");
            card.className = "menu-card";
            card.style.opacity = "0";
            card.style.transform = "translateY(30px)";

            const catLabel = formatCategoryName(item.category);
            let imageHTML;

            if (item.image) {
                imageHTML = `
                    <div class="card-image-wrapper">
                        <img src="${item.image}" alt="${item.name}" class="menu-card-img" loading="lazy">
                        <span class="card-category-tag">${catLabel}</span>
                    </div>`;
            } else {
                const gradientClass = CATEGORY_GRADIENTS[item.category] || "";
                imageHTML = `
                    <div class="card-image-wrapper ${gradientClass}">
                        <div class="placeholder-content">
                            <span class="placeholder-number">${item.menuNumber ? '#' + item.menuNumber : ''}</span>
                        </div>
                        <span class="card-category-tag">${catLabel}</span>
                    </div>`;
            }

            const priceHTML = formatPrice(item);

            card.innerHTML = `
                ${imageHTML}
                <div class="card-content">
                    <div class="card-header-row">
                        <h3 class="card-title">${item.name}</h3>
                        ${priceHTML}
                    </div>
                    ${item.description ? `<p class="card-description">${item.description}</p>` : ''}
                    <button class="add-to-cart-btn" data-id="${item.id}">
                        ${item.price === null ? 'Inquire' : 'Add to Selection'}
                    </button>
                </div>
            `;

            menuGrid.appendChild(card);

            requestAnimationFrame(() => {
                setTimeout(() => {
                    card.style.transition = "transform 0.8s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.8s cubic-bezier(0.16, 1, 0.3, 1)";
                    card.style.opacity = "1";
                    card.style.transform = "translateY(0)";
                }, index * 80);
            });
        });

        const addBtns = menuGrid.querySelectorAll(".add-to-cart-btn");
        addBtns.forEach(btn => {
            btn.addEventListener("click", (e) => {
                const itemId = e.target.getAttribute("data-id");
                const item = MENU_DATA.find(i => i.id === itemId);
                if (item && item.price === null) return;
                addToCart(itemId);

                const originalText = e.target.innerText;
                e.target.innerText = "Added to selection";
                e.target.style.backgroundColor = "var(--accent-gold)";
                e.target.style.color = "var(--bg-dark)";
                e.target.style.borderColor = "var(--accent-gold)";

                setTimeout(() => {
                    e.target.innerText = originalText;
                    e.target.style.backgroundColor = "";
                    e.target.style.color = "";
                    e.target.style.borderColor = "";
                }, 1200);
            });
        });
    }

    categoryFilters.addEventListener("click", (e) => {
        const targetBtn = e.target.closest(".filter-btn");
        if (!targetBtn) return;

        const currentActive = categoryFilters.querySelector(".filter-btn.active");
        if (currentActive) {
            currentActive.classList.remove("active");
            currentActive.setAttribute("aria-selected", "false");
        }

        targetBtn.classList.add("active");
        targetBtn.setAttribute("aria-selected", "true");

        const category = targetBtn.getAttribute("data-category");
        const cards = menuGrid.querySelectorAll(".menu-card");
        const gen = ++filterGen;

        if (cards.length === 0) {
            filterAndRender(category);
            return;
        }

        let completed = 0;
        cards.forEach((card) => {
            card.style.transition = "transform 0.4s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.4s cubic-bezier(0.16, 1, 0.3, 1)";
            card.style.opacity = "0";
            card.style.transform = "translateY(15px)";

            card.addEventListener("transitionend", function handler() {
                card.removeEventListener("transitionend", handler);
                if (gen !== filterGen) return;
                completed++;
                if (completed >= cards.length) {
                    filterAndRender(category);
                }
            });
        });
    });

    function filterAndRender(category) {
        let filtered;
        switch (category) {
            case "appetizers":
                filtered = MENU_DATA.filter(item =>
                    item.category === "appetizers" || item.category === "salads" || item.category === "soup"
                );
                break;
            case "rice-noodles":
                filtered = MENU_DATA.filter(item =>
                    item.category === "fried-rice" || item.category === "fried-noodles"
                );
                break;
            case "entrees":
                filtered = MENU_DATA.filter(item => item.category === "entrees");
                break;
            case "desserts":
                filtered = MENU_DATA.filter(item => item.category === "desserts");
                break;
            case "drinks":
                filtered = MENU_DATA.filter(item => item.category === "drinks");
                break;
            case "signatures":
                filtered = MENU_DATA.filter(item => item.category === "signatures");
                break;
            default:
                filtered = MENU_DATA;
        }
        renderMenu(filtered);
    }

    function toggleCart(isOpen) {
        if (isOpen) {
            cartOverlay.classList.add("active");
            cartDrawer.classList.add("active");
            cartDrawer.setAttribute("aria-hidden", "false");
            document.body.style.overflow = "hidden";
        } else {
            cartOverlay.classList.remove("active");
            cartDrawer.classList.remove("active");
            cartDrawer.setAttribute("aria-hidden", "true");
            document.body.style.overflow = "";
        }
    }

    cartTrigger.addEventListener("click", () => toggleCart(true));
    closeCart.addEventListener("click", () => toggleCart(false));
    cartOverlay.addEventListener("click", () => toggleCart(false));

    function addToCart(id) {
        const existingItem = cart.find(item => item.id === id);
        if (existingItem) {
            existingItem.quantity += 1;
        } else {
            const menuItem = MENU_DATA.find(item => item.id === id);
            if (!menuItem || menuItem.price === null) return;
            cart.push({ ...menuItem, quantity: 1 });
        }
        updateCart();
    }

    function updateQuantity(id, change) {
        const itemIndex = cart.findIndex(item => item.id === id);
        if (itemIndex > -1) {
            cart[itemIndex].quantity += change;
            if (cart[itemIndex].quantity <= 0) {
                cart.splice(itemIndex, 1);
            }
        }
        updateCart();
    }

    function updateCart() {
        const totalCount = cart.reduce((sum, item) => sum + item.quantity, 0);
        cartCount.innerText = totalCount;

        cartCount.style.transform = "scale(1.3)";
        setTimeout(() => {
            cartCount.style.transform = "scale(1)";
        }, 200);

        if (cart.length === 0) {
            cartItemsContainer.innerHTML = '<p class="empty-cart-msg">Your selection is currently empty.</p>';
            checkoutBtn.disabled = true;
        } else {
            cartItemsContainer.innerHTML = "";
            cart.forEach(item => {
                const itemEl = document.createElement("div");
                itemEl.className = "cart-item";
                itemEl.innerHTML = `
                    <div class="cart-item-info">
                        <div class="cart-item-title">${item.name}</div>
                        <div class="cart-item-price">$${(item.price * item.quantity).toFixed(2)}</div>
                    </div>
                    <div class="cart-item-control">
                        <button class="quantity-btn dec-btn" data-id="${item.id}">-</button>
                        <span class="quantity-display">${item.quantity}</span>
                        <button class="quantity-btn inc-btn" data-id="${item.id}">+</button>
                    </div>
                `;
                cartItemsContainer.appendChild(itemEl);
            });

            cartItemsContainer.querySelectorAll(".dec-btn").forEach(btn => {
                btn.addEventListener("click", () => updateQuantity(btn.dataset.id, -1));
            });
            cartItemsContainer.querySelectorAll(".inc-btn").forEach(btn => {
                btn.addEventListener("click", () => updateQuantity(btn.dataset.id, 1));
            });

            checkoutBtn.disabled = false;
        }

        const total = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);
        cartTotal.innerText = `$${total.toFixed(2)}`;
    }

    checkoutBtn.addEventListener("click", () => {
        alert("Thank you. Our private culinary hosts are preparing your gourmet wok-hei selection.");
        cart = [];
        updateCart();
        toggleCart(false);
    });

    const hamburger = document.getElementById("hamburger");
    const navMenu = document.getElementById("nav-menu");
    const navLinks = navMenu.querySelectorAll(".nav-link");

    function toggleMobileMenu(forceState) {
        const isOpen = forceState !== undefined ? forceState : !navMenu.classList.contains("open");
        if (isOpen) {
            navMenu.classList.add("open");
            hamburger.classList.add("active");
            hamburger.setAttribute("aria-expanded", "true");
            document.body.style.overflow = "hidden";
        } else {
            navMenu.classList.remove("open");
            hamburger.classList.remove("active");
            hamburger.setAttribute("aria-expanded", "false");
            document.body.style.overflow = "";
        }
    }

    hamburger.addEventListener("click", () => toggleMobileMenu());

    navLinks.forEach(link => {
        link.addEventListener("click", () => toggleMobileMenu(false));
    });

    categoryFilters.addEventListener("keydown", (e) => {
        const targetBtn = e.target.closest(".filter-btn");
        if (!targetBtn) return;

        const buttons = [...categoryFilters.querySelectorAll(".filter-btn")];
        const idx = buttons.indexOf(targetBtn);
        let nextIdx;

        if (e.key === "ArrowRight") {
            e.preventDefault();
            nextIdx = (idx + 1) % buttons.length;
        } else if (e.key === "ArrowLeft") {
            e.preventDefault();
            nextIdx = (idx - 1 + buttons.length) % buttons.length;
        } else {
            return;
        }

        const nextBtn = buttons[nextIdx];
        const currentActive = categoryFilters.querySelector(".filter-btn.active");
        if (currentActive) {
            currentActive.classList.remove("active");
            currentActive.setAttribute("aria-selected", "false");
        }
        nextBtn.classList.add("active");
        nextBtn.setAttribute("aria-selected", "true");
        nextBtn.focus();

        const category = nextBtn.getAttribute("data-category");
        const cards = menuGrid.querySelectorAll(".menu-card");
        const gen = ++filterGen;

        if (cards.length === 0) {
            filterAndRender(category);
            return;
        }

        let completed = 0;
        cards.forEach((card) => {
            card.style.transition = "transform 0.4s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.4s cubic-bezier(0.16, 1, 0.3, 1)";
            card.style.opacity = "0";
            card.style.transform = "translateY(15px)";

            card.addEventListener("transitionend", function handler() {
                card.removeEventListener("transitionend", handler);
                if (gen !== filterGen) return;
                completed++;
                if (completed >= cards.length) {
                    filterAndRender(category);
                }
            });
        });
    });

    filterAndRender("signatures");
});
