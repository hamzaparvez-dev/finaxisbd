<?php
/**
 * Template part for displaying single post content
 *
 * @package FinaxisBD
 */
?>

<article id="post-<?php the_ID(); ?>" <?php post_class(); ?>>
    <header class="entry-header">
        <?php the_title('<h1 class="entry-title">', '</h1>'); ?>
        <div class="entry-meta">
            <span class="posted-on"><?php echo get_the_date(); ?></span>
            <span class="byline"><?php echo esc_html__('by', 'finaxisbd'); ?> <?php the_author(); ?></span>
        </div>
    </header>

    <?php if (has_post_thumbnail()) : ?>
        <div class="post-thumbnail">
            <?php the_post_thumbnail('large'); ?>
        </div>
    <?php endif; ?>

    <div class="entry-content">
        <?php
        the_content();

        wp_link_pages(array(
            'before' => '<div class="page-links">' . esc_html__('Pages:', 'finaxisbd'),
            'after' => '</div>',
        ));
        ?>
    </div>

    <footer class="entry-footer">
        <?php
        $categories = get_the_category_list(', ');
        if ($categories) {
            echo '<span class="cat-links">' . esc_html__('Categories: ', 'finaxisbd') . $categories . '</span>';
        }
        
        $tags = get_the_tag_list('', ', ');
        if ($tags) {
            echo '<span class="tags-links">' . esc_html__('Tags: ', 'finaxisbd') . $tags . '</span>';
        }
        ?>
    </footer>
</article>

<?php
the_post_navigation(array(
    'prev_text' => '<span class="nav-subtitle">' . esc_html__('Previous:', 'finaxisbd') . '</span> <span class="nav-title">%title</span>',
    'next_text' => '<span class="nav-subtitle">' . esc_html__('Next:', 'finaxisbd') . '</span> <span class="nav-title">%title</span>',
));


