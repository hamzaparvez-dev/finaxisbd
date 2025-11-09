<?php
/**
 * Finaxis BD Theme Functions
 * 
 * @package FinaxisBD
 * @since 1.0.0
 */

if (!defined('ABSPATH')) {
    exit; // Exit if accessed directly
}

/**
 * Theme Setup
 */
function finaxisbd_setup() {
    // Add theme support
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('html5', array(
        'search-form',
        'comment-form',
        'comment-list',
        'gallery',
        'caption',
    ));
    
    // Register navigation menus
    register_nav_menus(array(
        'primary' => __('Primary Menu', 'finaxisbd'),
        'footer' => __('Footer Menu', 'finaxisbd'),
    ));
}
add_action('after_setup_theme', 'finaxisbd_setup');

/**
 * Enqueue scripts and styles
 */
function finaxisbd_scripts() {
    // Enqueue theme stylesheet
    wp_enqueue_style('finaxisbd-style', get_stylesheet_uri(), array(), '1.0.0');
    
    // Enqueue parent theme styles if using child theme
    if (is_child_theme()) {
        wp_enqueue_style('finaxisbd-parent-style', get_template_directory_uri() . '/style.css', array(), '1.0.0');
    }
    
    // Enqueue jQuery
    wp_enqueue_script('jquery');
    
    // Enqueue theme scripts
    wp_enqueue_script('finaxisbd-script', get_template_directory_uri() . '/js/main.js', array('jquery'), '1.0.0', true);
}
add_action('wp_enqueue_scripts', 'finaxisbd_scripts');

/**
 * Custom excerpt length
 */
function finaxisbd_excerpt_length($length) {
    return 30;
}
add_filter('excerpt_length', 'finaxisbd_excerpt_length');

/**
 * Custom excerpt more
 */
function finaxisbd_excerpt_more($more) {
    return '...';
}
add_filter('excerpt_more', 'finaxisbd_excerpt_more');

/**
 * Register widget areas
 */
function finaxisbd_widgets_init() {
    register_sidebar(array(
        'name' => __('Sidebar', 'finaxisbd'),
        'id' => 'sidebar-1',
        'description' => __('Add widgets here.', 'finaxisbd'),
        'before_widget' => '<section id="%1$s" class="widget %2$s">',
        'after_widget' => '</section>',
        'before_title' => '<h2 class="widget-title">',
        'after_title' => '</h2>',
    ));
    
    register_sidebar(array(
        'name' => __('Footer Widget Area', 'finaxisbd'),
        'id' => 'footer-1',
        'description' => __('Add widgets here.', 'finaxisbd'),
        'before_widget' => '<div id="%1$s" class="widget %2$s">',
        'after_widget' => '</div>',
        'before_title' => '<h3 class="widget-title">',
        'after_title' => '</h3>',
    ));
}
add_action('widgets_init', 'finaxisbd_widgets_init');

/**
 * Add custom logo support
 */
function finaxisbd_custom_logo_setup() {
    $defaults = array(
        'height' => 100,
        'width' => 400,
        'flex-height' => true,
        'flex-width' => true,
    );
    add_theme_support('custom-logo', $defaults);
}
add_action('after_setup_theme', 'finaxisbd_custom_logo_setup');


