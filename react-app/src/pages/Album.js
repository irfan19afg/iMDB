/**
 * @todo
 * this will be a page that will display a single album
 */
import React from 'react';
import { useParams, Link } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { Spinner, Alert, Container, Breadcrumb } from 'react-bootstrap';

const fetchAlbumDetails = async (id) => {
    const response = await fetch(`http://127.0.0.1:8000/api/albums/${id}/`);
    if (!response.ok) {
        throw new Error('Failed to fetch album details');
    }
    return response.json();
};

function Album() {
    const { id } = useParams();
    const { data, isLoading, error } = useQuery({
        queryKey: ['details', id],
        queryFn: () => fetchAlbumDetails(id),
    });

    if (isLoading) return <Spinner animation="border" />;
    if (error) return <Alert variant="danger">Error fetching album details: {error.message}</Alert>;

    return (
        <Container>
            <Breadcrumb>
                <Breadcrumb.Item linkAs={Link} linkProps={{ to: '/' }}>
                    Home
                </Breadcrumb.Item>
                <Breadcrumb.Item active>{data.title}</Breadcrumb.Item>
            </Breadcrumb>
            <h1>{data.title}</h1>
            <img 
                src={data.cover_image || '/no_cover.jpg'} 
                alt={data.title} 
                style={{ maxWidth: '100%' }} 
            />
            <p><strong>Release Year:</strong> {data.release_year}</p>
            <p><strong>Total Play Time:</strong> {data.total_playtime}</p>
            <p>{data.description}</p>
            <h3>Songs:</h3>
            <ul>
                {data.songs.map((song) => (
                    <li key={song.id}>
                        <strong>{song.title}</strong> ({song.running_time} seconds)
                    </li>
                ))}
            </ul>
        </Container>
    );
}

export default Album;



